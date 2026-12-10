#!/usr/bin/env python3
"""Check the curated collection manifest against its delivered files."""
import json
from pathlib import Path, PurePosixPath
import re
import sys
from urllib.parse import unquote, urlsplit

try:
    import yaml
except ModuleNotFoundError:
    sys.exit("PyYAML is required; use the verify-collection CI environment "
             "(python -m pip install pyyaml there), then rerun this check.")

ROOT = Path(__file__).resolve().parents[1]
UPSTREAM = "mattpocock/skills@49dd158d1076134a641b33efb035946536778336"
EXTERNAL_SKILLS = {
    "pennix-workflow-routing", "pennix-decision-grill", "pennix-chinese-tech-writing",
}
LINK = re.compile(r"\]\(([^)\n]+)\)")
REFERENCE = re.compile(r"^ {0,3}\[[^\]]+\]:[ \t]*(<[^>]+>|\S+)")


class UniqueLoader(yaml.SafeLoader):
    pass


def mapping(loader, node):
    values = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node)
        if key in values:
            raise ValueError(f"duplicate YAML key: {key}")
        values[key] = loader.construct_object(value_node)
    return values


UniqueLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, mapping)


def check_references(source, boundary, names):
    fence = None
    for line in source.read_text(encoding="utf-8").splitlines():
        marker = re.match(r"^\s*(`{3,}|~{3,})(.*)$", line)
        if marker and fence is None:
            fence = marker[1]
            continue
        if marker and fence and marker[1].startswith(fence) and not marker[2].strip():
            fence = None
            continue
        if fence:
            continue
        for name in re.findall(r"\$([a-z][a-z0-9-]*)\b", line):
            if name not in names | EXTERNAL_SKILLS:
                raise ValueError(f"{source}: unknown Skill reference ${name}")
        # shortcut: check Markdown file targets; add a full parser if HTML or anchor validation is needed.
        reference = REFERENCE.match(line)
        targets = [reference[1]] if reference else LINK.findall(re.sub(r"`+[^`]+`+", "", line))
        for raw in targets:
            link = raw[1:raw.index(">")] if raw.startswith("<") else raw.split()[0]
            target = urlsplit(link)
            if target.scheme in {"https", "http", "mailto"}:
                continue
            path = unquote(target.path)
            if target.scheme or target.netloc or path.startswith("/"):
                raise ValueError(f"{source}: unsupported link {link}")
            if path:
                resolved = (source.parent / path).resolve()
                if not resolved.is_relative_to(boundary) or not resolved.is_file():
                    raise ValueError(f"{source}: missing or out-of-member link {link}")


def check_provenance(member, path):
    note = (member / "UPSTREAM.md").read_text(encoding="utf-8")
    origins = [path.as_posix()]
    if member.name == "writing-shape":
        origins = [f"{path}/SKILL.md", "skills/in-progress/writing-beats/SKILL.md"]
    if (re.findall(r"`([^`\n]+@[0-9a-f]{40})`", note) != [UPSTREAM]
            or re.findall(r"`(skills/[^`\n]+)`", note) != origins):
        raise ValueError(f"invalid provenance: {member.name}")


def main():
    manifest = json.loads((ROOT / "collection.json").read_text(encoding="utf-8"),
                          object_pairs_hook=_unique_json)
    if (not isinstance(manifest, dict)
            or set(manifest) != {"schema", "name", "skills", "commands", "materialized"}
            or type(manifest["schema"]) is not int or manifest["schema"] != 1
            or manifest["name"] != "pennix-skills-extra"
            or not isinstance(manifest["skills"], dict) or len(manifest["skills"]) != 10
            or manifest["commands"] != {} or manifest["materialized"] != {}):
        raise ValueError("invalid collection manifest header")
    entries = manifest["skills"]
    names = set(entries)
    if any(path.is_symlink() or not (path.is_file() or path.is_dir())
           for path in (ROOT / "skills", *(ROOT / "skills").rglob("*"))):
        raise ValueError("Skill tree contains a link or special file")
    dirs = [path for path in (ROOT / "skills").glob("*/*") if path.is_dir()]
    if names != {path.name for path in dirs} or len(dirs) != len(names):
        raise ValueError("manifest members differ from delivered Skill directories")
    source_note = (ROOT / "UPSTREAM.md").read_text(encoding="utf-8")
    if ("PennixRv/pennix-skills-extra" not in source_note
            or "mattpocock/skills" not in source_note
            or f"`{UPSTREAM.split('@')[1]}`" not in source_note):
        raise ValueError("invalid root provenance")
    notice = (ROOT / "LICENSE").read_bytes()
    for name, entry in entries.items():
        if (not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name)
                or not isinstance(entry, dict) or set(entry) != {"path", "license"}):
            raise ValueError(f"invalid entry: {name}")
        if not isinstance(entry["path"], str):
            raise ValueError(f"unsafe entry path: {name}")
        path = PurePosixPath(entry["path"])
        if (path.is_absolute() or ".." in path.parts or path.name != name
                or str(path) != entry["path"] or len(path.parts) != 3
                or path.parts[0] != "skills"
                or path.parts[1] not in {"engineering", "productivity", "in-progress"}):
            raise ValueError(f"unsafe entry path: {name}")
        skill = ROOT.joinpath(*path.parts, "SKILL.md")
        text = skill.read_text(encoding="utf-8")
        match = re.match(r"\A---\r?\n(.*?)\r?\n---(?:\r?\n|$)", text, re.S)
        metadata = yaml.load(match[1], Loader=UniqueLoader) if match else None
        if (not isinstance(metadata, dict) or metadata.get("name") != name
                or not isinstance(metadata.get("description"), str)
                or not metadata["description"].strip()):
            raise ValueError(f"Skill identity or description invalid: {name}")
        if not text[match.end():].strip():
            raise ValueError(f"empty instructions: {name}")
        agent = yaml.load((skill.parent / "agents/openai.yaml").read_text(encoding="utf-8"),
                          Loader=UniqueLoader)
        if (not isinstance(agent, dict) or not isinstance(agent.get("interface"), dict)
                or not isinstance(agent["interface"].get("short_description"), str)
                or not agent["interface"]["short_description"].strip()
                or not isinstance(agent.get("policy", {}), dict)):
            raise ValueError(f"invalid agent description or discovery policy: {name}")
        if (metadata.get("disable-model-invocation", False) is not False
                or agent.get("policy", {}).get("allow_implicit_invocation", True) is not True):
            raise ValueError(f"default discovery disabled: {name}")
        if (entry["license"] != "LICENSE"
                or not (skill.parent / "LICENSE").is_file()
                or (skill.parent / "LICENSE").read_bytes() != notice):
            raise ValueError(f"complete MIT license missing or changed: {name}")
        check_provenance(skill.parent, path)
        for source in skill.parent.rglob("*.md"):
            check_references(source, skill.parent.resolve(), names)
    for source in [ROOT / "README.md", *(ROOT / "skills").glob("*/README.md")]:
        check_references(source, ROOT.resolve(), names)
    print(f"verified {len(names)} curated Skills")


def _unique_json(pairs):
    value = {}
    for key, item in pairs:
        if key in value:
            raise ValueError(f"duplicate JSON key: {key}")
        value[key] = item
    return value


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, TypeError, yaml.YAMLError) as error:
        print(f"collection invalid: {error}", file=sys.stderr)
        sys.exit(1)

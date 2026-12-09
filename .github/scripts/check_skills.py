#!/usr/bin/env python3
"""Repo checks for Keel Skills. Run from the repo root: python3 .github/scripts/check_skills.py"""
import json, pathlib, re, sys

ROOT = pathlib.Path(".")
ALLOWED = {"name", "description", "license", "metadata", "compatibility", "allowed-tools"}
errors = []

def err(msg):
    errors.append(msg)

market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
listed = {p["name"]: p for p in market["plugins"]}
readme = (ROOT / "README.md").read_text()

for pdir in sorted((ROOT / "plugins").iterdir()):
    if not pdir.is_dir():
        continue
    name = pdir.name
    if name not in listed:
        err(f"{name}: not listed in .claude-plugin/marketplace.json")
    elif listed[name]["source"] != f"./plugins/{name}":
        err(f"{name}: marketplace source should be ./plugins/{name}")
    pj = pdir / ".claude-plugin/plugin.json"
    if not pj.exists():
        err(f"{name}: missing .claude-plugin/plugin.json")
    elif json.loads(pj.read_text()).get("name") != name:
        err(f"{name}: plugin.json name does not match folder")
    if not (pdir / "README.md").exists():
        err(f"{name}: missing README.md")
    for sdir in sorted((pdir / "skills").iterdir()):
        skill = sdir / "SKILL.md"
        rel = skill.relative_to(ROOT)
        if not skill.exists():
            err(f"{rel}: missing")
            continue
        text = skill.read_text()
        m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
        if not m:
            err(f"{rel}: missing YAML frontmatter")
            continue
        keys = {l.split(":")[0].strip() for l in m.group(1).splitlines() if l and not l[0].isspace() and ":" in l}
        if keys - ALLOWED:
            err(f"{rel}: frontmatter keys not portable: {sorted(keys - ALLOWED)}")
        nm = re.search(r"^name:\s*(\S+)", m.group(1), re.M)
        if not nm or nm.group(1) != sdir.name:
            err(f"{rel}: name must match folder '{sdir.name}'")
        desc = re.search(r"^description:\s*>?-?\s*\n?(.*?)(?=^\S)", m.group(1) + "\nx:", re.M | re.S)
        if not desc or len(" ".join(desc.group(1).split())) > 1024:
            err(f"{rel}: description missing or over 1024 characters")
        if len(text.splitlines()) > 300:
            err(f"{rel}: over 300 lines; move detail into references/")
        for ref in set(re.findall(r"references/[A-Za-z0-9_.-]+\.md", text)):
            if not (sdir / ref).exists():
                err(f"{rel}: links to missing {ref}")
        if f"`{sdir.name}`" not in readme:
            err(f"README.md: skill `{sdir.name}` is not described")

for target in set(re.findall(r"\]\(((?:plugins|examples)/[^)#\s]+)", readme)):
    if not (ROOT / target).exists():
        err(f"README.md: broken link {target}")

if errors:
    print("\n".join(f"✘ {e}" for e in errors))
    sys.exit(1)
print(f"✔ {sum(1 for _ in ROOT.glob('plugins/*/skills/*/SKILL.md'))} skills in {len(listed)} plugins passed")

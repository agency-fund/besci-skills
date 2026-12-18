#!/usr/bin/env python3
"""
check_sync.py — keep bundled copies identical to their sources.

Several files are authored once at the repo root and shipped inside meta-skills
so they work in Claude Desktop / claude.ai, where the repo is not available:

  scripts/besci_validate.py         -> skills/besci-skill-creator/scripts/besci_validate.py
                                    -> skills/besci-eval/scripts/besci_validate.py
  docs/skill-spec.md                -> skills/besci-skill-creator/references/skill-spec.md
  docs/canonical-sources.md         -> skills/besci-skill-creator/references/canonical-sources.md
  template/skill-template/ (dir)    -> skills/besci-skill-creator/assets/skill-template/
  workflows/WORKFLOW-TEMPLATE.md    -> skills/besci-navigator/references/workflow-template.md
  skills/besci-skill-creator/references/checklist.md -> skills/besci-eval/references/checklist.md
  template/shared/citing-sources.md -> references/citing-sources.md in each skill that searches
                                       for studies or reads the studies it is given
  site/src/analytics.js             -> docs-site/public/analytics.js (Google Analytics for the docs)

Some text is shared as a block inside files rather than as a whole file:

  template/shared/voice.md          -> the block between VOICE_START and VOICE_END in
                                       template/skill-template/SKILL.md and in every
                                       skills/*/SKILL.md that carries the markers

Every skills/*/SKILL.md also carries a version line right after its frontmatter,
between the version-line markers: its version and the date of its last change,
taken from metadata.version and the top CHANGELOG.md entry. The text comes from
besci_validate.version_line, and the validator checks it (E057).

CI fails if a copy drifts. `--fix` overwrites the copies from the sources.
A pair is skipped (exit 0) if the target's skill folder does not exist yet.
Blocks are synced before files, so the template folder copy carries the current block.
The validator, not this script, checks that a skill carries the markers at all.
"""
from __future__ import annotations

import argparse
import filecmp
import os
import shutil
import sys

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

PAIRS = [
    ("scripts/besci_validate.py", "skills/besci-skill-creator/scripts/besci_validate.py"),
    ("scripts/besci_validate.py", "skills/besci-eval/scripts/besci_validate.py"),
    ("docs/skill-spec.md", "skills/besci-skill-creator/references/skill-spec.md"),
    ("docs/canonical-sources.md", "skills/besci-skill-creator/references/canonical-sources.md"),
    ("template/skill-template", "skills/besci-skill-creator/assets/skill-template"),
    ("workflows/WORKFLOW-TEMPLATE.md", "skills/besci-navigator/references/workflow-template.md"),
    ("skills/besci-skill-creator/references/checklist.md", "skills/besci-eval/references/checklist.md"),
    ("template/shared/citing-sources.md", "skills/assess-evidence-base/references/citing-sources.md"),
    ("template/shared/citing-sources.md", "skills/assess-evidence-transferability/references/citing-sources.md"),
    ("template/shared/citing-sources.md", "skills/estimate-expected-effect/references/citing-sources.md"),
    ("site/src/analytics.js", "docs-site/public/analytics.js"),
]

# Shared blocks: (source file, start marker, end marker). The markers must match the
# validator's VOICE_START and VOICE_END.
VOICE_START = "<!-- shared: template/shared/voice.md. Edit it there, then run scripts/check_sync.py --fix. -->"
VOICE_END = "<!-- /shared -->"
BLOCKS = [("template/shared/voice.md", VOICE_START, VOICE_END)]


def block_targets() -> list:
    """The skill template and every skill's SKILL.md, repo-relative."""
    out = ["template/skill-template/SKILL.md"]
    skills = os.path.join(ROOT, "skills")
    if os.path.isdir(skills):
        for name in sorted(os.listdir(skills)):
            if os.path.exists(os.path.join(skills, name, "SKILL.md")):
                out.append(f"skills/{name}/SKILL.md")
    return out


def sync_blocks(fix: bool) -> int:
    problems = 0
    for src_rel, start, end in BLOCKS:
        src = os.path.join(ROOT, src_rel)
        if not os.path.exists(src):
            print(f"FAIL  source missing: {src_rel}")
            problems += 1
            continue
        with open(src, encoding="utf-8") as fh:
            want = fh.read().strip()
        for rel in block_targets():
            path = os.path.join(ROOT, rel)
            with open(path, encoding="utf-8") as fh:
                text = fh.read()
            if start not in text:
                continue
            head, rest = text.split(start, 1)
            if end not in rest:
                print(f"FAIL  {rel} opens the {src_rel} block but has no closing {end}")
                problems += 1
                continue
            have, tail = rest.split(end, 1)
            if have.strip() == want:
                print(f"ok    {rel} (block from {src_rel})")
            elif fix:
                with open(path, "w", encoding="utf-8") as fh:
                    fh.write(f"{head}{start}\n{want}\n{end}{tail}")
                print(f"fixed {rel} (block from {src_rel})")
            else:
                print(f"FAIL  {rel}: the block differs from {src_rel}. Edit {src_rel}, then run: uv run scripts/check_sync.py --fix")
                problems += 1
    return problems


def _validator():
    """The repo's validator, imported from this folder, so both scripts share one version-line format."""
    sys.path.insert(0, HERE)
    import besci_validate
    return besci_validate


def sync_version_lines(fix: bool) -> int:
    """Write or check the version line in every skill's SKILL.md."""
    v = _validator()
    problems = 0
    skills = os.path.join(ROOT, "skills")
    for name in sorted(os.listdir(skills)) if os.path.isdir(skills) else []:
        path = os.path.join(skills, name, "SKILL.md")
        if not os.path.exists(path):
            continue
        rel = f"skills/{name}/SKILL.md"
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
        yaml_text, body = v.split_frontmatter(text)
        try:
            meta = (yaml.safe_load(yaml_text or "") or {}).get("metadata") or {}
        except yaml.YAMLError:
            meta = {}
        changelog_path = os.path.join(skills, name, "CHANGELOG.md")
        changelog = open(changelog_path, encoding="utf-8").read() if os.path.exists(changelog_path) else None
        want = v.version_line(str(meta.get("version") or ""), changelog)
        if yaml_text is None or want is None:
            print(f"FAIL  {rel}: cannot write the version line; it needs metadata.version and a top CHANGELOG.md entry '## <version> - YYYY-MM-DD'")
            problems += 1
            continue
        if v.version_block(body) == want:
            print(f"ok    {rel} (version line)")
            continue
        if not fix:
            print(f"FAIL  {rel}: the version line is missing or out of date. Run: uv run scripts/check_sync.py --fix")
            problems += 1
            continue
        frontmatter = text[: len(text) - len(body)]
        rest = v.strip_version_block(body).lstrip("\n")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(f"{frontmatter}\n{v.VERSION_START}\n{want}\n{v.VERSION_END}\n\n{rest}")
        print(f"fixed {rel} (version line)")
    return problems


def dirs_equal(a: str, b: str) -> bool:
    cmp = filecmp.dircmp(a, b, ignore=[".DS_Store", "__pycache__"])
    if cmp.left_only or cmp.right_only or cmp.diff_files or cmp.funny_files:
        return False
    return all(dirs_equal(os.path.join(a, d), os.path.join(b, d)) for d in cmp.common_dirs)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Check bundled copies match their sources.")
    ap.add_argument("--fix", action="store_true", help="Copy each source over its bundled copy.")
    args = ap.parse_args(argv)

    problems = sync_blocks(args.fix)
    problems += sync_version_lines(args.fix)
    for src_rel, dst_rel in PAIRS:
        src = os.path.join(ROOT, src_rel)
        dst = os.path.join(ROOT, dst_rel)
        skill_dir = os.path.join(ROOT, *dst_rel.split("/")[:2])
        if not os.path.exists(src):
            print(f"FAIL  source missing: {src_rel}")
            problems += 1
            continue
        if not os.path.isdir(skill_dir):
            print(f"skip  {dst_rel} (skill folder does not exist yet)")
            continue
        if args.fix:
            if os.path.isdir(src):
                if os.path.exists(dst):
                    shutil.rmtree(dst)
                shutil.copytree(src, dst, ignore=shutil.ignore_patterns(".DS_Store", "__pycache__"))
            else:
                os.makedirs(os.path.dirname(dst), exist_ok=True)
                shutil.copyfile(src, dst)
            print(f"fixed {dst_rel}")
            continue
        if not os.path.exists(dst):
            print(f"FAIL  {dst_rel} is missing. Run: uv run scripts/check_sync.py --fix")
            problems += 1
        elif os.path.isdir(src):
            if dirs_equal(src, dst):
                print(f"ok    {dst_rel}")
            else:
                print(f"FAIL  {dst_rel} differs from {src_rel}. Run: uv run scripts/check_sync.py --fix")
                problems += 1
        elif filecmp.cmp(src, dst, shallow=False):
            print(f"ok    {dst_rel}")
        else:
            print(f"FAIL  {dst_rel} differs from {src_rel}. Run: uv run scripts/check_sync.py --fix")
            problems += 1
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())

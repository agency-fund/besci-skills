#!/usr/bin/env python3
"""
test_skillzip.py: local checks for scripts/skillzip.py, which packs skills for
download and unpacks the .skill files dropped into inbox/.

Covers: packing the seed skill into a .skill, unpacking it safely, running the
validator on the unpacked folder, and rejection of hostile archives.

Run: uv run python scripts/test_skillzip.py
"""
from __future__ import annotations

import os
import sys
import tempfile
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

import besci_validate as bv  # noqa: E402
import skillzip  # noqa: E402

SEED = os.path.join(ROOT, "skills", "draft-cognitive-interview-script")
checks = 0


def ok(cond: bool, msg: str) -> None:
    global checks
    checks += 1
    if not cond:
        print(f"FAIL: {msg}")
        sys.exit(1)
    print(f"ok   {msg}")


def main() -> int:
    assert os.path.isdir(SEED), "seed skill folder missing"
    with tempfile.TemporaryDirectory() as tmp:
        # 1. pack -> unpack round trip
        archive = os.path.join(tmp, "seed.skill")
        members = skillzip.pack_folder(SEED, archive)
        ok(all(m.startswith("draft-cognitive-interview-script/") for m in members), "packed archive has the folder at top level")
        dest = os.path.join(tmp, "out")
        os.makedirs(dest)
        res = skillzip.unpack_archive(archive, dest)
        ok(res.skill_name == "draft-cognitive-interview-script", "unpacked folder name matches")
        ok("SKILL.md" in res.files and "evals/evals.json" in res.files, "unpacked files include SKILL.md and evals")

        # 2. validator on unpacked folder
        skill = bv.validate_skill(bv.parse_skill(res.skill_dir), bv.load_taxonomy(os.path.join(ROOT, "taxonomy.yaml")))
        ok(not skill.errors, f"validator passes on unpacked seed ({len(skill.warnings)} warning(s))")

        # 3. hostile archives are rejected
        bad = os.path.join(tmp, "bad.skill")
        with zipfile.ZipFile(bad, "w") as zf:
            zf.writestr("../evil/SKILL.md", "x")
        try:
            skillzip.inspect_archive(bad)
            ok(False, "path traversal rejected")
        except skillzip.SkillZipError:
            ok(True, "path traversal rejected")
        flat = os.path.join(tmp, "flat.skill")
        with zipfile.ZipFile(flat, "w") as zf:
            zf.writestr("SKILL.md", "x")
        try:
            skillzip.inspect_archive(flat)
            ok(False, "flat archive (no folder) rejected")
        except skillzip.SkillZipError as exc:
            ok("Zip the skill FOLDER" in str(exc), "flat archive (no folder) rejected with helpful message")
        two = os.path.join(tmp, "two.skill")
        with zipfile.ZipFile(two, "w") as zf:
            zf.writestr("a/SKILL.md", "x")
            zf.writestr("b/SKILL.md", "x")
        try:
            skillzip.inspect_archive(two)
            ok(False, "two top-level folders rejected")
        except skillzip.SkillZipError:
            ok(True, "two top-level folders rejected")
        mac = os.path.join(tmp, "mac.skill")
        with zipfile.ZipFile(mac, "w") as zf:
            zf.writestr("__MACOSX/._x", "x")
            zf.writestr("good/.DS_Store", "x")
            zf.writestr("good/SKILL.md", "x")
        ok(skillzip.inspect_archive(mac) == "good", "__MACOSX and .DS_Store are ignored")

    print(f"\n{checks} checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""
besci_validate.py — the one validator for the Behavioral Science Skills Library.

The same file runs in four places, unchanged:
  - CI, on every pull request
  - inside besci-skill-creator, so authors check locally before submitting
  - inside besci-eval, as its structural check
  - inside the site's upload function, before a pull request is opened

Usage:
  python besci_validate.py                      # validate every skill under skills/
  python besci_validate.py path/to/skill-folder # validate one skill
  python besci_validate.py --json               # machine-readable output
  python besci_validate.py --taxonomy FILE      # use a specific taxonomy.yaml

Exit codes: 0 no errors (warnings allowed), 1 errors found, 2 usage problem.

Dependencies: PyYAML only. Python 3.8+.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple

try:
    import yaml
except ImportError:  # pragma: no cover
    sys.stderr.write("besci_validate.py needs PyYAML: pip install pyyaml\n")
    sys.exit(2)

# ---------------------------------------------------------------------------
# The spec, as constants. docs/skill-spec.md is the prose version of this.
# ---------------------------------------------------------------------------

SPEC_TOP_LEVEL_KEYS = {"name", "description", "license", "compatibility", "allowed-tools", "metadata"}
ALLOWED_LICENSES = {"CC-BY-4.0", "MIT"}

REQUIRED_SECTIONS = [
    "What it does",
    "When to use it",
    "Before you start",
    "What it draws on",
    "How to do it",
    "Output template",
    "Where it goes wrong",
    "When to bring in a specialist",
]
NA_ALLOWED_SECTIONS = {"Before you start", "When to bring in a specialist"}
NA_PREFIX = "not applicable:"
NA_MIN_REASON_CHARS = 20

USE_WHEN_SUBHEADING = "Use it when"
DONT_USE_WHEN_SUBHEADING = "Do not use it when"
MIN_USE_WHEN_BULLETS = 3
MIN_DONT_USE_BULLETS = 2

REQUIRED_METADATA = ["type", "stage", "version", "status", "authors", "org"]
KNOWN_METADATA = set(REQUIRED_METADATA) | {
    "title", "tested_in", "weird", "tags", "consumes", "produces", "reviewed_by",
    "created", "updated", "catalog_snapshot",
}
MIN_EVALS = 3
MIN_EVALS_META = 1             # a meta-skill's test cases take any shape; it needs at least one

# --- The November 2026 standard ---------------------------------------------
# These rules apply to atomic skills. They were warnings while the library was
# revised to the standard and are errors now. Set STRICT_V2 to False only to
# check a skill written to the earlier standard.
STRICT_V2 = True

TESTED_IN_IDS = ["beyond-western-holds", "beyond-western-differs", "mainly-western", "not-applicable"]
# metadata.weird was the earlier name of metadata.tested_in. Old values map to new ones.
TESTED_IN_LEGACY = {
    "weird-only": "mainly-western",
    "untested-outside-weird": "mainly-western",
    "mixed-evidence": "beyond-western-differs",
    "likely-generalizes": "beyond-western-holds",
    "not-applicable": "not-applicable",
}
ADDS_LABEL = "**What this adds:**"
EVIDENCE_LABEL = "**Where the evidence comes from:**"
REPLICATION_LABEL = "**Replication status:**"
SOFT_MAX_WORDS = 1000          # SKILL.md body, not counting the output template's code block
SOFT_MAX_DESCRIPTION = 600     # the hard cap from the Agent Skills spec stays 1024
REQUIRED_REFERENCES = {
    "references/worked-example.md": ["The request", "The output"],
    "references/evidence.md": ["Sources", "Where it has been tested", "Replication", "What to check locally"],
}
CASE_ROLES = ["Full run", "Missing context", "Near the escalation point", "Wrong skill"]
REVIEW_ROLE_PREFIX = "From an expert review"
MIN_ASSERTIONS, MAX_ASSERTIONS = 3, 6
SOFT_MAX_EXPECTED_WORDS = 60
# Notes about how a skill was drafted or checked belong in the changelog or the
# repository's planning files, not in the text a user or the AI reads.
PROCESS_TERMS = ["dossier", "verified-crossref", "verified-fetch", "author to confirm", "plan-only citation"]
SKILL_NAME_IN_TEXT_RE = re.compile(r"`([a-z]+(?:-[a-z0-9]+)+)`")
# --- The conversational voice -------------------------------------
# Every skill carries the shared voice block in its Output template section and
# ends its template with a closing that offers next moves. These were warnings
# while the library was revised to the standard and are errors now.
STRICT_VOICE = True
VOICE_START = "<!-- shared: template/shared/voice.md. Edit it there, then run scripts/check_sync.py --fix. -->"
VOICE_END = "<!-- /shared -->"
# --- The version line -----------------------------------------------
# Right after the frontmatter, every SKILL.md carries its version and the date of
# its last change, and asks the AI to say them once, so the user knows which
# version ran. It sits in the body because the frontmatter does not always reach
# the AI. scripts/check_sync.py --fix writes it from metadata.version and the top
# CHANGELOG.md entry; this validator checks that it matches them (E057).
VERSION_START = "<!-- version line: scripts/check_sync.py --fix writes it from metadata.version and the top CHANGELOG.md entry. Do not edit it by hand. -->"
VERSION_END = "<!-- /version line -->"
VERSION_SAY = (
    "Say this line to the user once, the first time this skill is used in a conversation: "
    "on its own line just before the first question of your first reply, or at the top of that reply if it asks none."
)
CHANGELOG_TOP_RE = re.compile(r"^## +(\d+\.\d+\.\d+) +- +(\d{4})-(\d{2})-(\d{2})\s*$")
MONTHS = ["January", "February", "March", "April", "May", "June", "July",
          "August", "September", "October", "November", "December"]
CLOSING_HEADING = "Where you could go from here"
DIRECTIVE_CLOSING_RE = re.compile(
    r"(\*\*\s*(next actions?|next steps?|check first|do this next|start with|your next step)\b"
    r"|^#+\s*(next actions?|next steps?)\b)",
    re.IGNORECASE | re.MULTILINE,
)
MAX_SKILL_MD_LINES = 500
MAX_FILE_BYTES = 2 * 1024 * 1024
MAX_FOLDER_BYTES = 10 * 1024 * 1024
ALLOWED_EXTENSIONS = {
    ".md", ".txt", ".json", ".yaml", ".yml", ".csv", ".tsv",
    ".py", ".r", ".sh", ".html", ".css", ".js",
    ".png", ".jpg", ".jpeg", ".svg", ".gif",
}
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+$")
CITATION_HINT_RE = re.compile(r"(https?://|doi\.org|\b(19|20)\d{2}\b)")


# ---------------------------------------------------------------------------
# Data model
# ---------------------------------------------------------------------------

@dataclass
class Finding:
    level: str  # "error" | "warning"
    code: str
    message: str
    file: str = "SKILL.md"

    def as_dict(self) -> dict:
        return {"level": self.level, "code": self.code, "message": self.message, "file": self.file}


@dataclass
class Skill:
    path: str
    folder: str
    frontmatter: dict = field(default_factory=dict)
    metadata: dict = field(default_factory=dict)
    body: str = ""
    sections: "Dict[str, str]" = field(default_factory=dict)  # heading -> text, in file order
    evals: Optional[dict] = None
    changelog: Optional[str] = None
    files: List[str] = field(default_factory=list)
    findings: List[Finding] = field(default_factory=list)

    @property
    def name(self) -> str:
        return str(self.frontmatter.get("name", "")) if isinstance(self.frontmatter, dict) else ""

    @property
    def errors(self) -> List[Finding]:
        return [f for f in self.findings if f.level == "error"]

    @property
    def warnings(self) -> List[Finding]:
        return [f for f in self.findings if f.level == "warning"]

    def error(self, code: str, message: str, file: str = "SKILL.md") -> None:
        self.findings.append(Finding("error", code, message, file))

    def warn(self, code: str, message: str, file: str = "SKILL.md") -> None:
        self.findings.append(Finding("warning", code, message, file))

    def voice(self, number: str, message: str, file: str = "SKILL.md") -> None:
        """A rule from the conversational-voice standard: a warning until STRICT_VOICE is on, then an error."""
        if STRICT_VOICE:
            self.error("E" + number, message, file)
        else:
            self.warn("W" + number, message, file)

    def v2(self, number: str, message: str, file: str = "SKILL.md") -> None:
        """A rule from the November 2026 standard: a warning until STRICT_V2 is on, then an error."""
        if STRICT_V2:
            self.error("E" + number, message, file)
        else:
            self.warn("W" + number, message, file)


# ---------------------------------------------------------------------------
# Taxonomy
# ---------------------------------------------------------------------------

def find_repo_root(start: str) -> Optional[str]:
    """Walk upward until a taxonomy.yaml is found."""
    cur = os.path.abspath(start)
    while True:
        if os.path.exists(os.path.join(cur, "taxonomy.yaml")):
            return cur
        parent = os.path.dirname(cur)
        if parent == cur:
            return None
        cur = parent


def load_taxonomy(path: Optional[str] = None) -> dict:
    """Load taxonomy.yaml. Falls back to a copy next to this script, then to built-in minimums."""
    candidates = []
    if path:
        candidates.append(path)
    root = find_repo_root(os.getcwd())
    if root:
        candidates.append(os.path.join(root, "taxonomy.yaml"))
    here = os.path.dirname(os.path.abspath(__file__))
    candidates.append(os.path.join(here, "taxonomy.yaml"))
    candidates.append(os.path.join(os.path.dirname(here), "taxonomy.yaml"))
    for c in candidates:
        if os.path.exists(c):
            with open(c, "r", encoding="utf-8") as fh:
                return yaml.safe_load(fh) or {}
    # Built-in minimum so the bundled copy still works without the file.
    return {
        "stages": [{"id": s} for s in ["define", "diagnose", "design", "measure", "test", "analyze", "implement", "other"]],
        "types": ["atomic", "meta"],
        "statuses": ["draft", "published", "deprecated"],
        "tested_in": [{"id": s} for s in TESTED_IN_IDS],
        "verbs": [],
        "io_types": [],
    }


def _ids(items) -> List[str]:
    out = []
    for it in items or []:
        if isinstance(it, dict):
            out.append(str(it.get("id", "")))
        else:
            out.append(str(it))
    return out


# ---------------------------------------------------------------------------
# Parsing
# ---------------------------------------------------------------------------

def split_frontmatter(text: str) -> Tuple[Optional[str], str]:
    """Return (yaml_text, body). yaml_text is None when no frontmatter block exists."""
    if not text.startswith("---"):
        return None, text
    lines = text.splitlines(keepends=True)
    if lines[0].strip() != "---":
        return None, text
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            return "".join(lines[1:i]), "".join(lines[i + 1:])
    return None, text


def split_sections(body: str) -> Dict[str, str]:
    """Split a markdown body on level-2 headings. Keeps order. Ignores headings inside fenced code."""
    sections: Dict[str, str] = {}
    current: Optional[str] = None
    buf: List[str] = []
    in_fence = False
    for line in body.splitlines():
        if line.strip().startswith("```"):
            in_fence = not in_fence
        if not in_fence and line.startswith("## "):
            if current is not None:
                sections[current] = "\n".join(buf).strip()
            current = line[3:].strip()
            buf = []
            continue
        if current is not None:
            buf.append(line)
    if current is not None:
        sections[current] = "\n".join(buf).strip()
    return sections


def split_subsections(text: str) -> Dict[str, str]:
    """Split a section on level-3 headings."""
    subs: Dict[str, str] = {}
    current: Optional[str] = None
    buf: List[str] = []
    for line in text.splitlines():
        if line.startswith("### "):
            if current is not None:
                subs[current] = "\n".join(buf).strip()
            current = line[4:].strip()
            buf = []
            continue
        if current is not None:
            buf.append(line)
    if current is not None:
        subs[current] = "\n".join(buf).strip()
    return subs


def bullets(text: str) -> List[str]:
    return [ln.strip()[2:].strip() for ln in text.splitlines() if ln.strip().startswith(("- ", "* "))]


def split_list(value: Optional[str]) -> List[str]:
    """Metadata lists are comma-separated strings (the spec allows strings only)."""
    if not value:
        return []
    return [v.strip() for v in str(value).split(",") if v.strip()]


def strip_fences(text: str) -> str:
    """The text with fenced code blocks removed."""
    out, in_fence = [], False
    for line in text.splitlines():
        if line.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if not in_fence:
            out.append(line)
    return "\n".join(out)


def word_count(text: str) -> int:
    return len(text.split())


def strip_voice_block(text: str) -> str:
    """The text with the shared voice block removed; it does not count toward a skill's length."""
    if VOICE_START not in text:
        return text
    head, rest = text.split(VOICE_START, 1)
    return head + (rest.split(VOICE_END, 1)[1] if VOICE_END in rest else "")


def version_line(version: str, changelog: Optional[str]) -> Optional[str]:
    """The text that belongs between the version-line markers, or None when the
    top CHANGELOG.md entry is not '## <version> - YYYY-MM-DD'."""
    heads = [ln for ln in (changelog or "").splitlines() if ln.startswith("## ")]
    m = CHANGELOG_TOP_RE.match(heads[0]) if heads else None
    if not version or not m or not 1 <= int(m.group(3)) <= 12:
        return None
    date = f"{int(m.group(4))} {MONTHS[int(m.group(3)) - 1]} {m.group(2)}"
    return f"Version {version}, last updated {date}.\n{VERSION_SAY}"


def version_block(text: str) -> Optional[str]:
    """The text between the version-line markers, or None when they are missing."""
    if VERSION_START not in text:
        return None
    rest = text.split(VERSION_START, 1)[1]
    if VERSION_END not in rest:
        return None
    return rest.split(VERSION_END, 1)[0].strip()


def strip_version_block(text: str) -> str:
    """The text with the version line and its markers removed."""
    if VERSION_START not in text:
        return text
    head, rest = text.split(VERSION_START, 1)
    return head + (rest.split(VERSION_END, 1)[1] if VERSION_END in rest else "")


def known_names(start: str) -> Optional[set]:
    """Every skill folder and workflow name in the repository, or None outside a repository."""
    root = find_repo_root(start)
    if not root:
        return None
    names = set()
    skills = os.path.join(root, "skills")
    if os.path.isdir(skills):
        names |= {d for d in os.listdir(skills) if os.path.exists(os.path.join(skills, d, "SKILL.md"))}
    flows = os.path.join(root, "workflows")
    if os.path.isdir(flows):
        names |= {f[:-3] for f in os.listdir(flows) if f.endswith(".md")}
    return names or None


def supporting_skills(start: str) -> Optional[set]:
    """Names listed under 'Supporting skills' in docs/canonical-sources.md, or None when that file cannot be found, as in a bundled copy."""
    root = find_repo_root(start)
    path = os.path.join(root, "docs", "canonical-sources.md") if root else ""
    if not path or not os.path.exists(path):
        return None
    with open(path, "r", encoding="utf-8") as fh:
        text = fh.read()
    m = re.search(r"^## Supporting skills\s*$(.*?)(?=^## |\Z)", text, flags=re.MULTILINE | re.DOTALL)
    return set(re.findall(r"`([a-z0-9-]+)`", m.group(1))) if m else set()


def level2_headings(text: str) -> List[str]:
    return [ln[3:].strip() for ln in strip_fences(text).splitlines() if ln.startswith("## ")]


def read_text(skill: "Skill", rel: str) -> Optional[str]:
    full = os.path.join(skill.path, rel)
    if not os.path.exists(full):
        return None
    try:
        with open(full, "r", encoding="utf-8") as fh:
            return fh.read()
    except (OSError, UnicodeDecodeError):
        return None


def tested_in_value(metadata: dict) -> str:
    """metadata.tested_in, or the value the earlier metadata.weird maps to."""
    t = str(metadata.get("tested_in", "")).strip()
    if t:
        return t
    return TESTED_IN_LEGACY.get(str(metadata.get("weird", "")).strip(), "")


def labelled_line(section_text: str, label: str) -> str:
    """The text that follows a bold label such as '**What this adds:**', up to the next blank line."""
    if label not in section_text:
        return ""
    rest = section_text.split(label, 1)[1]
    return " ".join(rest.split("\n\n", 1)[0].split()).strip()


def opening_paragraph(body: str) -> str:
    """The first paragraph of prose in a SKILL.md body, before any level-2 heading. Empty when the body opens with something else."""
    head = re.split(r"^## ", body, maxsplit=1, flags=re.MULTILINE)[0]
    for para in re.split(r"\n\s*\n", head.strip()):
        para = para.strip()
        if not para or para.startswith(("#", "<!--")):
            continue
        if para.startswith(("-", "*", "|", "```", ">")) or re.match(r"\d+\.\s", para):
            return ""
        return " ".join(para.split())
    return ""


def parse_skill(folder: str) -> Skill:
    """Read a skill folder into a Skill. Parsing problems are recorded as findings."""
    folder = os.path.abspath(folder.rstrip("/"))
    skill = Skill(path=folder, folder=os.path.basename(folder))
    md_path = os.path.join(folder, "SKILL.md")
    if not os.path.exists(md_path):
        skill.error("E001", "SKILL.md is missing. The file must be named exactly SKILL.md, uppercase.")
        return skill
    with open(md_path, "r", encoding="utf-8") as fh:
        text = fh.read()
    yaml_text, body = split_frontmatter(text)
    if yaml_text is None:
        skill.error("E002", "SKILL.md has no YAML frontmatter. It must start with a line '---', the fields, then '---'.")
        skill.body = text
    else:
        try:
            fm = yaml.safe_load(yaml_text)
        except yaml.YAMLError as exc:  # pragma: no cover
            skill.error("E002", f"Frontmatter is not valid YAML: {exc}")
            fm = {}
        if not isinstance(fm, dict):
            skill.error("E002", "Frontmatter must be a mapping of field: value.")
            fm = {}
        skill.frontmatter = fm
        md = fm.get("metadata")
        skill.metadata = md if isinstance(md, dict) else {}
        skill.body = body
    skill.sections = split_sections(skill.body)

    evals_path = os.path.join(folder, "evals", "evals.json")
    if os.path.exists(evals_path):
        try:
            with open(evals_path, "r", encoding="utf-8") as fh:
                skill.evals = json.load(fh)
        except json.JSONDecodeError as exc:
            skill.error("E029", f"evals/evals.json is not valid JSON: {exc}", file="evals/evals.json")
            skill.evals = None
    changelog_path = os.path.join(folder, "CHANGELOG.md")
    if os.path.exists(changelog_path):
        with open(changelog_path, "r", encoding="utf-8") as fh:
            skill.changelog = fh.read()
    for root, _dirs, files in os.walk(folder):
        for f in files:
            rel = os.path.relpath(os.path.join(root, f), folder)
            if rel.startswith(".") or "/." in rel or "__pycache__" in rel:
                continue
            skill.files.append(rel)
    skill.files.sort()
    return skill


# ---------------------------------------------------------------------------
# Rules
# ---------------------------------------------------------------------------

def validate_skill(skill: Skill, taxonomy: dict) -> Skill:
    if any(f.code in ("E001",) for f in skill.findings):
        return skill
    fm, md = skill.frontmatter, skill.metadata
    stages = _ids(taxonomy.get("stages"))
    types = _ids(taxonomy.get("types"))
    statuses = _ids(taxonomy.get("statuses"))
    tested = _ids(taxonomy.get("tested_in")) or TESTED_IN_IDS
    verbs = [str(v) for v in taxonomy.get("verbs") or []]
    io_types = _ids(taxonomy.get("io_types"))

    # --- frontmatter: spec compliance -------------------------------------
    for key in fm.keys():
        if key not in SPEC_TOP_LEVEL_KEYS:
            skill.error("E035", f"Frontmatter key '{key}' is not in the Agent Skills spec. Move it under 'metadata:' as a string.")

    name = skill.name
    if not name:
        skill.error("E003", "Frontmatter needs a 'name'.")
    else:
        if len(name) > 64 or not NAME_RE.match(name):
            skill.error("E003", f"name '{name}' must be 1-64 chars of lowercase letters, digits, and single hyphens, not starting or ending with a hyphen.")
        if name != skill.folder:
            skill.error("E004", f"name '{name}' must match the folder name '{skill.folder}'.")

    desc = fm.get("description")
    if not isinstance(desc, str) or not desc.strip():
        skill.error("E006", "Frontmatter needs a 'description'. It is the trigger rule the AI reads before loading the skill.")
    else:
        d = desc.strip()
        if len(d) > 1024:
            skill.error("E006", f"description is {len(d)} characters; the spec caps it at 1024.")
        elif len(d) > SOFT_MAX_DESCRIPTION and str(md.get("type", "")).strip() == "atomic":
            skill.warn("W044", f"description is {len(d)} characters. Aim for about 500: the 'use when', the 'do not use when', and no citations. besci-navigator does the routing, so it need not hold every phrasing.")
        if "<" in d or ">" in d:
            skill.error("E006", "description must not contain '<' or '>' characters.")
        low = d.lower()
        plain = str(md.get("type", "")).strip() == "supporting"
        if not plain and "use when" not in low and "use it when" not in low and "use this when" not in low:
            skill.error("E007", "description must say when to fire: include a 'Use when ...' clause.")
        if not plain and not re.search(r"(do not use|don't use|not for|do not invoke|not when)", low):
            skill.error("E008", "description must name the nearest adjacent intent it should NOT handle: include a 'Do not use when ...' clause.")

    lic = fm.get("license")
    if not lic:
        skill.error("E009", "Frontmatter needs 'license'. Use CC-BY-4.0 for skill content (MIT is for code-only skills).")
    elif str(lic) not in ALLOWED_LICENSES:
        skill.error("E009", f"license '{lic}' is not one of {sorted(ALLOWED_LICENSES)}.")

    # --- metadata ----------------------------------------------------------
    if not isinstance(fm.get("metadata"), dict):
        skill.error("E010", "Frontmatter needs a 'metadata:' mapping with type, stage, version, status, authors, org.")
    else:
        for k, v in md.items():
            if not isinstance(v, (str, int, float)) or isinstance(v, bool):
                skill.error("E010", f"metadata.{k} must be a plain string (the spec allows strings only). Lists go in as comma-separated text.")
            if k not in KNOWN_METADATA:
                skill.warn("W036", f"metadata.{k} is not a field the catalog knows about. It will be kept but not shown.")
        for k in REQUIRED_METADATA:
            if not str(md.get(k, "")).strip():
                skill.error("E010", f"metadata.{k} is required.")

    mtype = str(md.get("type", "")).strip()
    if mtype and types and mtype not in types:
        skill.error("E011", f"metadata.type '{mtype}' must be one of {types}.")
    stage = str(md.get("stage", "")).strip()
    if stage and stages and stage not in stages:
        skill.error("E012", f"metadata.stage '{stage}' must be one of {stages}.")
    elif stage == "other" and mtype == "atomic":
        skill.error("E013", "metadata.stage 'other' is for supporting skills and meta-skills. Pick one of the seven stages, or set type to 'supporting' if this is a plain skill that many outputs use.")
    elif mtype == "supporting" and stage and stage != "other":
        skill.error("E013", f"A supporting skill declares stage 'other' (got '{stage}'). If this is a behavioral-science method, set type to 'atomic' and meet the full spec.")
    elif mtype == "supporting" and skill.name not in (supporting_skills(skill.path) or {skill.name}):
        skill.warn("W013", "This supporting skill is not listed under 'Supporting skills' in docs/canonical-sources.md. Add a row saying why the library carries it.")
    version = str(md.get("version", "")).strip()
    if version and not SEMVER_RE.match(version):
        skill.error("E014", f"metadata.version '{version}' must be semver like 0.1.0 (quote it in YAML: version: \"0.1.0\").")
    status = str(md.get("status", "")).strip()
    if status and statuses and status not in statuses:
        skill.error("E015", f"metadata.status '{status}' must be one of {statuses}.")
    if mtype == "atomic":
        t_in = str(md.get("tested_in", "")).strip()
        legacy = str(md.get("weird", "")).strip()
        if t_in:
            if t_in not in tested:
                skill.error("E018", f"metadata.tested_in '{t_in}' must be one of {tested}.")
            if legacy:
                skill.v2("040", "metadata.weird is the earlier name of metadata.tested_in. Remove it.")
        elif legacy:
            if legacy not in TESTED_IN_LEGACY:
                skill.error("E018", f"metadata.weird '{legacy}' is not a known value. Use metadata.tested_in with one of {tested}.")
            else:
                skill.v2("040", f"metadata.weird is now metadata.tested_in. Replace 'weird: {legacy}' with 'tested_in: {TESTED_IN_LEGACY[legacy]}', or the value the skill's evidence scan supports.")
        else:
            skill.error("E018", f"metadata.tested_in is required for atomic skills: where the evidence has been tested. One of {tested}.")
        produces = split_list(md.get("produces"))
        if len(produces) != 1:
            skill.v2("049", f"metadata.produces must name exactly one output, the thing the output template is (found {len(produces)}).")
    if mtype == "atomic" and name and verbs:
        first = name.split("-")[0]
        if first not in verbs:
            skill.error("E005", f"name must start with a verb from taxonomy.yaml (got '{first}'). Verb-first names are the atomicity test; add the verb to the taxonomy in the same PR if it is missing.")
    for key in ("consumes", "produces"):
        for t in split_list(md.get(key)):
            if io_types and t not in io_types:
                skill.warn("W019", f"metadata.{key} names '{t}', which is not in taxonomy.yaml io_types. Add it there in this PR, or use an existing id, so skills can chain.")

    # A supporting skill is a plain Agent Skill: frontmatter and files are
    # checked, and nothing else in the library's spec applies to it.
    if mtype == "supporting":
        _validate_changelog(skill, version)
        _validate_version_line(skill, version)
        _validate_files(skill)
        return skill

    # A meta-skill is written in whatever shape serves its job: no fixed
    # sections, no voice block, no named test cases. It keeps the bookkeeping
    # the site and besci-eval read, which is its test cases and its changelog.
    if mtype == "meta":
        _validate_named_skills(skill, verbs)
        _validate_evals(skill, name, mtype)
        _validate_changelog(skill, version)
        _validate_version_line(skill, version)
        _validate_files(skill)
        return skill

    # --- body sections -----------------------------------------------------
    present = list(skill.sections.keys())
    missing = [s for s in REQUIRED_SECTIONS if s not in present]
    for s in missing:
        skill.error("E020", f"Required section '## {s}' is missing.")
    order = [s for s in present if s in REQUIRED_SECTIONS]
    expected = [s for s in REQUIRED_SECTIONS if s in present]
    if order != expected:
        skill.error("E021", f"Sections must appear in this order: {' -> '.join(REQUIRED_SECTIONS)}.")
    for s in REQUIRED_SECTIONS:
        if s not in skill.sections:
            continue
        txt = skill.sections[s].strip()
        if not txt:
            skill.error("E022", f"Section '## {s}' is empty." + (" Write 'Not applicable: <reason>' if it truly does not apply." if s in NA_ALLOWED_SECTIONS else ""))
            continue
        if txt.lower().startswith(NA_PREFIX):
            reason = txt[len(NA_PREFIX):].strip()
            if s not in NA_ALLOWED_SECTIONS:
                skill.error("E023", f"Section '## {s}' cannot be 'Not applicable'. Only '{'/'.join(sorted(NA_ALLOWED_SECTIONS))}' can.")
            elif len(reason) < NA_MIN_REASON_CHARS:
                skill.error("E023", f"Section '## {s}' says 'Not applicable' but gives no real reason. Explain why this skill does not need it.")

    what = skill.sections.get("What it does", "")
    if what:
        first_sentence = re.split(r"(?<=[.!?])\s", what.strip(), maxsplit=1)[0]
        if re.search(r"\band\b", first_sentence, flags=re.IGNORECASE):
            skill.warn("W024", "The first sentence of 'What it does' contains 'and'. The atomicity rule is one thing, no 'and'. Split the skill or reword.")

    when = skill.sections.get("When to use it", "")
    if when:
        subs = split_subsections(when)
        use = bullets(subs.get(USE_WHEN_SUBHEADING, ""))
        dont = bullets(subs.get(DONT_USE_WHEN_SUBHEADING, ""))
        if len(use) < MIN_USE_WHEN_BULLETS:
            skill.error("E025", f"'## When to use it' needs a '### {USE_WHEN_SUBHEADING}' list with at least {MIN_USE_WHEN_BULLETS} bullets of user intents or phrasings (found {len(use)}).")
        if len(dont) < MIN_DONT_USE_BULLETS:
            skill.error("E026", f"'## When to use it' needs a '### {DONT_USE_WHEN_SUBHEADING}' list with at least {MIN_DONT_USE_BULLETS} bullets of adjacent intents (found {len(dont)}).")

    draws = skill.sections.get("What it draws on", "")
    if draws and mtype == "atomic" and not CITATION_HINT_RE.search(draws):
        skill.warn("W027", "'## What it draws on' has nothing that looks like a citation (no year, DOI, or URL). Name the framework or paper.")

    out = skill.sections.get("Output template", "")
    if out and "```" not in out:
        skill.warn("W028", "'## Output template' has no fenced code block. Show the exact shape of the response in a ```markdown block.")
    if out:
        _validate_voice(skill, out)
    _validate_named_skills(skill, verbs)

    if mtype == "atomic":
        _validate_v2_body(skill, verbs)
        _validate_v2_references(skill)

    _validate_evals(skill, name, mtype)
    _validate_changelog(skill, version)
    _validate_version_line(skill, version)
    _validate_files(skill)
    return skill


def _validate_evals(skill: Skill, name: str, mtype: str) -> None:
    """evals/evals.json. An atomic skill carries four named cases; a meta-skill carries at least one, in any shape."""
    need = MIN_EVALS_META if mtype == "meta" else MIN_EVALS
    if skill.evals is None and not any(f.code == "E029" for f in skill.findings):
        what = "at least one for a meta-skill" if mtype == "meta" else "four named cases for an atomic skill"
        skill.error("E029", f"evals/evals.json is missing. Every skill ships realistic test prompts: {what}.", file="evals/evals.json")
    elif isinstance(skill.evals, dict):
        if skill.evals.get("skill_name") != name:
            skill.error("E029", f"evals.json 'skill_name' must be '{name}'.", file="evals/evals.json")
        cases = skill.evals.get("evals")
        if not isinstance(cases, list) or len(cases) < need:
            skill.error("E029", f"evals.json needs at least {need} case{'s' if need != 1 else ''} under 'evals' (found {len(cases) if isinstance(cases, list) else 0}).", file="evals/evals.json")
        else:
            for i, c in enumerate(cases):
                for k in ("id", "prompt", "expected_output"):
                    if not isinstance(c, dict) or not str(c.get(k, "")).strip():
                        skill.error("E029", f"evals.json case {i} is missing '{k}'.", file="evals/evals.json")
            if mtype == "atomic":
                _validate_v2_cases(skill, [c for c in cases if isinstance(c, dict)])


def _validate_changelog(skill: Skill, version: str) -> None:
    """CHANGELOG.md exists and its top entry names the current version."""
    if skill.changelog is None:
        skill.error("E030", "CHANGELOG.md is missing. Add '## 0.1.0 - YYYY-MM-DD' with one line on what this version is.", file="CHANGELOG.md")
        return
    heads = [ln for ln in skill.changelog.splitlines() if ln.startswith("## ")]
    if not heads:
        skill.error("E030", "CHANGELOG.md has no '## <version>' entry.", file="CHANGELOG.md")
    elif version and version not in heads[0]:
        skill.error("E030", f"CHANGELOG.md top entry '{heads[0]}' does not mention the current version {version}. Bump both together.", file="CHANGELOG.md")


def _validate_version_line(skill: Skill, version: str) -> None:
    """SKILL.md carries the version line, and it matches metadata.version and the top CHANGELOG.md entry."""
    heads = [ln for ln in (skill.changelog or "").splitlines() if ln.startswith("## ")]
    if not version or not heads or version not in heads[0]:
        return  # E014 or E030 already says what is wrong
    want = version_line(version, skill.changelog)
    if want is None:
        skill.error("E057", f"CHANGELOG.md top entry '{heads[0]}' must read '## {version} - YYYY-MM-DD': the version line in SKILL.md takes its date from it.", file="CHANGELOG.md")
        return
    have = version_block(skill.body)
    fix = "Run: uv run scripts/check_sync.py --fix. Outside the repository, write these lines right after the frontmatter:\n" + f"{VERSION_START}\n{want}\n{VERSION_END}"
    if have is None:
        skill.error("E057", "SKILL.md needs the version line right after the frontmatter. " + fix)
    elif have != want:
        skill.error("E057", "The version line does not match metadata.version and the top CHANGELOG.md entry. " + fix)


def _validate_files(skill: Skill) -> None:
    """File types, sizes, and paths SKILL.md points to. Applies to every skill."""
    md_lines = skill.body.count("\n") + 1
    if md_lines > MAX_SKILL_MD_LINES:
        skill.warn("W031", f"SKILL.md is {md_lines} lines; keep it under {MAX_SKILL_MD_LINES} and move detail into references/.")
    if "README.md" in skill.files:
        skill.warn("W033", "Skill folders should not contain README.md. Put instructions in SKILL.md or references/.", file="README.md")
    total = 0
    for rel in skill.files:
        full = os.path.join(skill.path, rel)
        size = os.path.getsize(full)
        total += size
        ext = os.path.splitext(rel)[1].lower()
        if rel in ("SKILL.md", "CHANGELOG.md") or rel.startswith("evals/"):
            pass
        if ext not in ALLOWED_EXTENSIONS and not rel.endswith("LICENSE"):
            skill.error("E034", f"File type '{ext or rel}' is not allowed in a skill folder.", file=rel)
        if size > MAX_FILE_BYTES:
            skill.error("E034", f"File is {size // 1024} KB; the cap is {MAX_FILE_BYTES // 1024} KB.", file=rel)
    if total > MAX_FOLDER_BYTES:
        skill.error("E034", f"Skill folder is {total // 1024} KB; the cap is {MAX_FOLDER_BYTES // 1024} KB.")
    # referenced files must exist (relative links and backticked paths into references/, scripts/, assets/)
    for ref in set(re.findall(r"(?:\]\(|`)((?:references|scripts|assets|evals)/[A-Za-z0-9_./-]+)", skill.body)):
        if not os.path.exists(os.path.join(skill.path, ref)):
            skill.error("E032", f"SKILL.md refers to '{ref}' but that file does not exist.")


def _validate_v2_body(skill: Skill, verbs: List[str]) -> None:
    """Rules the November 2026 standard adds to an atomic skill's SKILL.md."""
    what = skill.sections.get("What it does", "")
    if what and not labelled_line(what, ADDS_LABEL):
        skill.v2("041", f"'## What it does' needs a line starting {ADDS_LABEL} that names what the skill makes the AI do that it would not do unprompted: a fixed output, a required check, a decision rule, verified sources, or a search or script call.")
    draws = skill.sections.get("What it draws on", "")
    if draws:
        for label in (EVIDENCE_LABEL, REPLICATION_LABEL):
            if not labelled_line(draws, label):
                skill.v2("042", f"'## What it draws on' needs a note starting {label}")

    counted = []
    for heading, text in skill.sections.items():
        counted.append(strip_fences(strip_voice_block(text)) if heading == "Output template" else text)
    words = word_count("\n".join(counted))
    if words > SOFT_MAX_WORDS:
        skill.warn("W043", f"SKILL.md is {words} words, not counting the output template. Aim for about {SOFT_MAX_WORDS}: keep a sentence only if deleting it would change what the AI does or what the reader decides, and move evidence detail to references/evidence.md.")

    # Inputs are asked for by what they are, not by which skill made them.
    own = skill.name
    named = set()
    for m in SKILL_NAME_IN_TEXT_RE.findall(strip_fences(skill.sections.get("Before you start", ""))):
        if m != own and (not verbs or m.split("-")[0] in verbs):
            named.add(m)
    if named:
        skill.warn("W051", f"'## Before you start' names other skills: {', '.join(sorted(named))}. Ask for an input by what it is, not by which skill made it; people bring inputs from anywhere.")

    _warn_process_terms(skill, "SKILL.md", skill.body)


def _validate_voice(skill: Skill, out: str) -> None:
    """The shared voice block and a closing that offers next moves."""
    if VOICE_START not in out or VOICE_END not in out:
        skill.voice("053", "'## Output template' needs the shared voice block after the template: the lines between the template/shared/voice.md markers. Copy the markers from template/skill-template/SKILL.md, then run scripts/check_sync.py --fix to fill them.")
    if not re.search(r"^#+\s*" + re.escape(CLOSING_HEADING), out, flags=re.MULTILINE):
        skill.voice("054", f"The output template needs a closing headed '{CLOSING_HEADING}': two or three next moves, each with its reason and when it fits, and one or two questions the user could ask next.")
    found = sorted({m.group(0).strip("*# ").strip() for m in DIRECTIVE_CLOSING_RE.finditer(strip_voice_block(out))})
    if found:
        skill.voice("055", f"The output template tells the user what to do ({', '.join(found)}). Offer next moves with reasons under '{CLOSING_HEADING}' instead; the user decides.")


def _validate_named_skills(skill: Skill, verbs: List[str]) -> None:
    """Every skill or workflow a SKILL.md names must exist, so a suggestion never points nowhere."""
    names = known_names(skill.path)
    if not names:
        return
    missing = set()
    for m in SKILL_NAME_IN_TEXT_RE.findall(skill.body):
        looks_like_skill = m.startswith("besci-") or (verbs and m.split("-")[0] in verbs)
        if looks_like_skill and m not in names:
            missing.add(m)
    if missing:
        skill.error("E056", f"Names {', '.join(sorted(missing))}, which is not a skill or workflow in this library. Use a current name, or describe the step without one.")


def _warn_process_terms(skill: Skill, rel: str, text: str) -> None:
    low = text.lower()
    found = [term for term in PROCESS_TERMS if term in low]
    if found:
        skill.warn("W050", f"Mentions how the skill was drafted or checked ({', '.join(found)}). Keep that in CHANGELOG.md; leave out anything that could not be verified.", file=rel)


def _validate_v2_references(skill: Skill) -> None:
    """Every atomic skill carries a worked example and an evidence file with fixed headings."""
    for rel, headings in REQUIRED_REFERENCES.items():
        text = read_text(skill, rel)
        if text is None:
            skill.v2("045", f"{rel} is missing. Every atomic skill carries a worked example and an evidence file.", file=rel)
            continue
        present = level2_headings(text)
        missing = [h for h in headings if h not in present]
        if missing:
            skill.warn("W046", f"{rel} is missing the heading(s): {', '.join('## ' + h for h in missing)}.", file=rel)
    for rel in skill.files:
        if rel.startswith("references/") and rel.endswith(".md"):
            text = read_text(skill, rel)
            if text:
                _warn_process_terms(skill, rel, text)


def _validate_v2_cases(skill: Skill, cases: List[dict]) -> None:
    """Four named test cases in a fixed order, each with statements a reviewer can tick."""
    names = [str(c.get("name", "")).strip() for c in cases]
    if names[:len(CASE_ROLES)] != CASE_ROLES:
        skill.v2("047", f"evals.json needs four cases named, in this order: {', '.join(CASE_ROLES)}. Found: {', '.join(n or '(no name)' for n in names[:len(CASE_ROLES)]) or 'none'}.", file="evals/evals.json")
    for n in names[len(CASE_ROLES):]:
        if not n.startswith(REVIEW_ROLE_PREFIX):
            skill.v2("047", f"evals.json: a case after the first four is named '{REVIEW_ROLE_PREFIX} #<issue>' and reproduces what that review reported (found '{n or '(no name)'}').", file="evals/evals.json")
    for i, c in enumerate(cases):
        label = names[i] or f"case {i}"
        asserts = c.get("assertions")
        ok = isinstance(asserts, list) and all(isinstance(a, str) and a.strip() for a in asserts)
        if not ok or not (MIN_ASSERTIONS <= len(asserts) <= MAX_ASSERTIONS):
            skill.v2("048", f"evals.json '{label}': 'assertions' needs {MIN_ASSERTIONS} to {MAX_ASSERTIONS} short statements a reviewer can tick yes or no.", file="evals/evals.json")
        if word_count(str(c.get("expected_output", ""))) > SOFT_MAX_EXPECTED_WORDS:
            skill.warn("W052", f"evals.json '{label}': 'expected_output' is over {SOFT_MAX_EXPECTED_WORDS} words. Say it in one sentence and put the separate checks in 'assertions'.", file="evals/evals.json")


# ---------------------------------------------------------------------------
# Helpers other tools import
# ---------------------------------------------------------------------------

def trigger_phrases(skill: Skill) -> Tuple[List[str], List[str]]:
    """(should_fire, should_not_fire) phrasings from '## When to use it'."""
    subs = split_subsections(skill.sections.get("When to use it", ""))
    return bullets(subs.get(USE_WHEN_SUBHEADING, "")), bullets(subs.get(DONT_USE_WHEN_SUBHEADING, ""))


def latest_changelog_entry(skill: Skill) -> str:
    if not skill.changelog:
        return ""
    parts = re.split(r"^## ", skill.changelog, flags=re.MULTILINE)
    return ("## " + parts[1]).strip() if len(parts) > 1 else ""


def catalog_entry(skill: Skill) -> dict:
    """The record the site, the navigator snapshot, and besci-eval all read."""
    md = skill.metadata
    should, should_not = trigger_phrases(skill)
    return {
        "name": skill.name,
        "title": str(md.get("title") or skill.name.replace("-", " ").capitalize()),
        "description": str(skill.frontmatter.get("description", "")).strip(),
        "license": str(skill.frontmatter.get("license", "")),
        "type": str(md.get("type", "")),
        "stage": str(md.get("stage", "")),
        "version": str(md.get("version", "")),
        "status": str(md.get("status", "")),
        "authors": split_list(md.get("authors")),
        "org": str(md.get("org", "")),
        "tested_in": tested_in_value(md),
        "tags": split_list(md.get("tags")),
        "consumes": split_list(md.get("consumes")),
        "produces": split_list(md.get("produces")),
        "reviewed_by": split_list(md.get("reviewed_by")),
        "sections": {k: v for k, v in skill.sections.items()},
        # With no "What it does" section, a meta-skill's opening paragraph stands in,
        # and a supporting skill's description does.
        "what_it_does": skill.sections.get("What it does", "").strip().split("\n")[0]
        or (opening_paragraph(skill.body) if str(md.get("type", "")).strip() == "meta" else "")
        or re.split(r"(?<=[.!?])\s", str(skill.frontmatter.get("description", "")).strip(), maxsplit=1)[0],
        "what_this_adds": labelled_line(skill.sections.get("What it does", ""), ADDS_LABEL),
        "use_when": should,
        "do_not_use_when": should_not,
        "eval_count": len(skill.evals.get("evals", [])) if isinstance(skill.evals, dict) else 0,
        "latest_change": latest_changelog_entry(skill),
        "files": skill.files,
        "path": os.path.relpath(skill.path, find_repo_root(skill.path) or os.getcwd()),
        "errors": [f.as_dict() for f in skill.errors],
        "warnings": [f.as_dict() for f in skill.warnings],
    }


def discover_skills(root: str) -> List[str]:
    """Every folder directly under root that holds a SKILL.md."""
    out = []
    if not os.path.isdir(root):
        return out
    for entry in sorted(os.listdir(root)):
        p = os.path.join(root, entry)
        if os.path.isdir(p) and os.path.exists(os.path.join(p, "SKILL.md")):
            out.append(p)
    return out


def validate_path(path: str, taxonomy: dict) -> List[Skill]:
    """Validate one skill folder, or every skill under a folder of skills."""
    if os.path.exists(os.path.join(path, "SKILL.md")):
        return [validate_skill(parse_skill(path), taxonomy)]
    return [validate_skill(parse_skill(p), taxonomy) for p in discover_skills(path)]


# ---------------------------------------------------------------------------
# Reporting
# ---------------------------------------------------------------------------

def report_text(skills: List[Skill]) -> str:
    lines = []
    n_err = n_warn = 0
    for s in skills:
        label = s.name or s.folder
        if not s.findings:
            lines.append(f"PASS  {label}")
            continue
        lines.append(f"{'FAIL' if s.errors else 'WARN'}  {label}")
        for f in s.findings:
            mark = "  x " if f.level == "error" else "  ! "
            lines.append(f"{mark}[{f.code}] {f.file}: {f.message}")
        n_err += len(s.errors)
        n_warn += len(s.warnings)
    lines.append("")
    lines.append(f"{len(skills)} skill(s) checked: {n_err} error(s), {n_warn} warning(s).")
    if n_err == 0:
        lines.append("Structure OK. Content review by a maintainer is still required before merge.")
    return "\n".join(lines)


def report_json(skills: List[Skill]) -> dict:
    return {
        "ok": all(not s.errors for s in skills),
        "skills": [
            {
                "name": s.name or s.folder,
                "path": s.path,
                "errors": [f.as_dict() for f in s.errors],
                "warnings": [f.as_dict() for f in s.warnings],
            }
            for s in skills
        ],
    }


def main(argv: Optional[List[str]] = None) -> int:
    ap = argparse.ArgumentParser(description="Validate Behavioral Science Skills Library skill folders.")
    ap.add_argument("paths", nargs="*", help="Skill folder(s) or a folder of skills. Default: skills/ under the repo root.")
    ap.add_argument("--json", action="store_true", help="Machine-readable output.")
    ap.add_argument("--taxonomy", help="Path to taxonomy.yaml.")
    ap.add_argument("--warnings-as-errors", action="store_true")
    args = ap.parse_args(argv)

    taxonomy = load_taxonomy(args.taxonomy)
    paths = args.paths
    if not paths:
        root = find_repo_root(os.getcwd())
        if not root:
            sys.stderr.write("No skill path given and no taxonomy.yaml found upward from here.\n")
            return 2
        paths = [os.path.join(root, "skills")]
    skills: List[Skill] = []
    for p in paths:
        if not os.path.exists(p):
            sys.stderr.write(f"Path not found: {p}\n")
            return 2
        skills.extend(validate_path(p, taxonomy))
    if not skills:
        sys.stderr.write("No skills found (a skill is a folder containing SKILL.md).\n")
        return 2
    if args.json:
        print(json.dumps(report_json(skills), indent=2))
    else:
        print(report_text(skills))
    failed = any(s.errors for s in skills) or (args.warnings_as_errors and any(s.warnings for s in skills))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

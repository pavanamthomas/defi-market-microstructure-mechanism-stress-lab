"""Schema checks. Not economic review."""

from __future__ import annotations

from pathlib import Path

import yaml

REQUIRED = (
    "id",
    "repository",
    "domain",
    "subdomain",
    "difficulty",
    "learning_objective",
    "stem",
    "options",
    "correct_option",
    "solution_summary",
    "derivation",
    "assumptions",
    "distractor_rationales",
    "misconception_tags",
    "difficulty_rationale",
    "uniqueness_audit",
    "references",
    "verification",
    "revision_notes",
    "option_flip_map",
)
DIFFICULTIES = {"Medium", "Hard", "Expert"}
LETTERS = list("ABCDEFGHIJ")


def validate_item(item: dict, path: Path) -> list[str]:
    err = []
    loc = str(path)
    for k in REQUIRED:
        if k not in item:
            err.append(f"{loc}: missing {k}")
    if err:
        return err
    if item["difficulty"] not in DIFFICULTIES:
        err.append(f"{loc}: bad difficulty")
    opts = item["options"]
    if set(opts) != set(LETTERS):
        err.append(f"{loc}: options must be A–J")
    texts = [str(opts[k]).strip().lower() for k in LETTERS]
    if len(set(texts)) != 10:
        err.append(f"{loc}: duplicate option text")
    key = item["correct_option"]
    if key not in LETTERS:
        err.append(f"{loc}: key not A–J")
    if set(item["distractor_rationales"]) != set(LETTERS) - {key}:
        err.append(f"{loc}: distractor_rationales")
    if not 1 <= len(item["references"]) <= 5:
        err.append(f"{loc}: refs")
    for k in ("primary", "invariant", "independent"):
        if k not in item["verification"] or not str(item["verification"][k]).strip():
            err.append(f"{loc}: verification.{k}")
    if set(item["misconception_tags"]) != set(LETTERS) - {key}:
        err.append(f"{loc}: tags")
    return err


def validate_dir(root: Path) -> list[str]:
    err: list[str] = []
    ids = []
    for path in sorted(root.rglob("*.yaml")):
        item = yaml.safe_load(path.read_text())
        err.extend(validate_item(item, path))
        ids.append(item.get("id", ""))
    if len(ids) != len(set(ids)):
        err.append("duplicate ids")
    return err

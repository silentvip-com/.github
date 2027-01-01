#!/usr/bin/env python3
"""Check that every issue form and the chooser config in .github/ISSUE_TEMPLATE parse and are well formed.

GitHub silently drops a form with a YAML or schema mistake from the New issue chooser, so this fails loudly instead.
It also fails when a dropdown still offers a "YYYY Qn" quarter that has ended (before the current quarter, UTC), so a
hand-kept quarter list cannot go stale unnoticed; the workflow runs it weekly for that reason.
Usage: check-issue-forms.py [directory]   (default .github/ISSUE_TEMPLATE)
Set CHECK_TODAY=YYYY-MM-DD to check as of another date.
"""
import datetime
import os
import pathlib
import re
import sys

import yaml

TYPES = {"markdown", "textarea", "input", "dropdown", "checkboxes"}
QUARTER = re.compile(r"^(\d{4}) Q([1-4])$")
errors = []


def today():
    given = os.environ.get("CHECK_TODAY")
    if given:
        return datetime.date.fromisoformat(given)
    return datetime.datetime.now(datetime.timezone.utc).date()


def current_quarter():
    d = today()
    return (d.year, (d.month - 1) // 3 + 1)


def err(path, msg):
    errors.append(f"{path}: {msg}")


def check_form(path, data):
    for key in ("name", "description", "body"):
        if not data.get(key):
            err(path, f"missing required key '{key}'")
    body = data.get("body")
    if body is None:
        return
    if not isinstance(body, list) or not body:
        err(path, "'body' must be a non-empty list")
        return
    ids = set()
    if all(isinstance(i, dict) and i.get("type") == "markdown" for i in body):
        err(path, "'body' needs at least one field that is not markdown")
    for n, item in enumerate(body, 1):
        where = f"body item {n}"
        if not isinstance(item, dict):
            err(path, f"{where} is not a mapping")
            continue
        kind = item.get("type")
        if kind not in TYPES:
            err(path, f"{where} has invalid type {kind!r} (expected one of {', '.join(sorted(TYPES))})")
        attrs = item.get("attributes")
        if not isinstance(attrs, dict):
            err(path, f"{where} has no 'attributes' mapping")
            attrs = {}
        item_id = item.get("id")
        if item_id is not None:
            if not isinstance(item_id, str) or not item_id:
                err(path, f"{where} has an invalid id {item_id!r}")
            elif item_id in ids:
                err(path, f"{where} repeats id '{item_id}'")
            else:
                ids.add(item_id)
        elif kind != "markdown":
            err(path, f"{where} ({kind}) has no id")
        if kind == "markdown":
            if not attrs.get("value"):
                err(path, f"{where} (markdown) has no attributes.value")
            continue
        if not attrs.get("label"):
            err(path, f"{where} ({item_id}) has no attributes.label")
        if kind in ("dropdown", "checkboxes"):
            opts = attrs.get("options")
            if not isinstance(opts, list) or not opts:
                err(path, f"{where} ({item_id}) needs a non-empty attributes.options list")
            elif kind == "dropdown" and len(set(map(str, opts))) != len(opts):
                err(path, f"{where} ({item_id}) has duplicate options")
            if isinstance(opts, list):
                now = current_quarter()
                for opt in opts:
                    m = QUARTER.match(str(opt).strip())
                    if m and (int(m[1]), int(m[2])) < now:
                        err(path, f"{where} ({item_id}) offers {opt}, which has ended (current quarter {now[0]} Q{now[1]})")


def check_config(path, data):
    if "blank_issues_enabled" in data and not isinstance(data["blank_issues_enabled"], bool):
        err(path, "'blank_issues_enabled' must be true or false")
    links = data.get("contact_links", [])
    if not isinstance(links, list):
        err(path, "'contact_links' must be a list")
        return
    for n, link in enumerate(links, 1):
        if not isinstance(link, dict):
            err(path, f"contact link {n} is not a mapping")
            continue
        for key in ("name", "url", "about"):
            if not link.get(key):
                err(path, f"contact link {n} is missing '{key}'")
        if link.get("url") and not str(link["url"]).startswith("https://"):
            err(path, f"contact link {n} url must start with https://")


def main():
    root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".github/ISSUE_TEMPLATE")
    files = sorted(list(root.glob("*.yml")) + list(root.glob("*.yaml")))
    if not files:
        print(f"no issue forms found in {root}", file=sys.stderr)
        return 1
    for path in files:
        try:
            data = yaml.safe_load(path.read_text(encoding="utf-8"))
        except yaml.YAMLError as e:
            err(path, f"YAML does not parse: {e}")
            continue
        if not isinstance(data, dict):
            err(path, "top level must be a mapping")
            continue
        (check_config if path.stem == "config" else check_form)(path, data)
    for e in errors:
        flat = " ".join(e.split())
        print(f"::error file={flat.split(':', 1)[0]}::{flat}")
    print(f"{len(files)} file(s) checked, {len(errors)} problem(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())

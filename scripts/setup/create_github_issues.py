"""Create labels, sprint milestones (S0-S11) and task issues (T-01..T-32) on GitHub.

Uses only the GitHub REST API through `gh api`, so it needs the GitHub CLI (`gh`)
installed and logged in (`gh auth login`) with write access to the repo.
Adding issues to a GitHub Projects board uses `gh project item-add`, which also needs
the `project` scope:  gh auth refresh -s project

Usage (from the repo root):
    python scripts/setup/create_github_issues.py --dry-run
    python scripts/setup/create_github_issues.py
    python scripts/setup/create_github_issues.py \\
        --project-owner rag-pubmed-icd-diagnostic-ai --project-number 1

The script is idempotent: existing labels are updated, existing milestones and issues
(matched by "T-xx:" title prefix) are skipped, so it is safe to run again.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

REPO = (
    "rag-pubmed-icd-diagnostic-ai/"
    "rag-and-pubmed-api-supported-ai-system-for-icd-based-diagnostic-test-recommendation"
)
TASKS_FILE = Path(__file__).with_name("tasks.json")
EPIC_NAMES = {
    "E0": "Hazırlık",
    "E1": "Semptom çıkarımı",
    "E2": "Aday tanılar",
    "E3": "RAG ve kanıt",
    "E4": "Açıklanabilirlik ve arayüz",
    "E5": "Entegrasyon ve değerlendirme",
    "E6": "Teslim",
}
OWNER_NAMES = {"helin": "Helin", "gurbet": "Gurbet", "ortak": "Ortak (Helin + Gurbet)"}


class GhError(RuntimeError):
    pass


def gh(args: list[str], dry_run: bool) -> str:
    """Run a gh command. In dry-run mode, print it and return an empty string."""
    if dry_run:
        print("  [dry-run] gh " + " ".join(args[:4]))
        return ""
    result = subprocess.run(["gh", *args], capture_output=True, text=True)
    if result.returncode != 0:
        raise GhError(result.stderr.strip() or result.stdout.strip())
    return result.stdout


def api(method: str, path: str, payload: dict | None, dry_run: bool) -> object:
    """Call the GitHub REST API with a JSON payload and return the parsed response."""
    args = ["api", "-X", method, path]
    if payload is not None:
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as tmp:
            json.dump(payload, tmp, ensure_ascii=False)
        args += ["--input", tmp.name]
    out = gh(args, dry_run)
    return json.loads(out) if out.strip() else None


def get_all(path: str, dry_run: bool) -> list[dict]:
    """GET every page of a list endpoint."""
    if dry_run:
        return []
    items: list[dict] = []
    page = 1
    while True:
        sep = "&" if "?" in path else "?"
        chunk = api("GET", f"{path}{sep}per_page=100&page={page}", None, dry_run) or []
        items += chunk
        if len(chunk) < 100:
            return items
        page += 1


def issue_body(task: dict) -> str:
    acceptance = "\n".join(f"- [ ] {item}" for item in task["acceptance"])
    return (
        f"## Açıklama\n\n{task['description']}\n\n"
        f"## Kabul kriterleri\n\n{acceptance}\n\n"
        "## Bilgiler\n\n"
        "| Alan | Değer |\n|---|---|\n"
        f"| Görev | {task['id']} |\n"
        f"| Epic | {task['epic']} {EPIC_NAMES[task['epic']]} |\n"
        f"| Sorumlu | {OWNER_NAMES[task['owner']]} |\n"
        f"| Başlangıç sprinti | {task['sprint']} |\n"
        f"| Gereksinim | {task['req']} |\n"
        f"| Bağımlılıklar | {task['depends'] or '-'} |\n\n"
        "Bitti sayılması için CONTRIBUTING.md'deki *Definition of Done* listesine bakın."
    )


def main() -> int:
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("--repo", default=REPO)
    parser.add_argument("--dry-run", action="store_true", help="Print commands, change nothing")
    parser.add_argument("--no-assign", action="store_true", help="Do not set assignees")
    parser.add_argument("--project-owner", help="Owner of a GitHub Projects board")
    parser.add_argument("--project-number", type=int, help="Number of that Projects board")
    args = parser.parse_args()

    data = json.loads(TASKS_FILE.read_text(encoding="utf-8"))
    repo, dry = args.repo, args.dry_run
    base = f"repos/{repo}"

    print("1/4 Labels")
    for label in data["labels"]:
        fields = {"color": label["color"], "description": label["description"]}
        try:
            api("POST", f"{base}/labels", {"name": label["name"], **fields}, dry)
            print(f"  + {label['name']}")
        except GhError:
            api("PATCH", f"{base}/labels/{label['name']}", fields, dry)
            print(f"  ~ {label['name']} (updated)")

    print("2/4 Milestones (sprints)")
    milestones = {m["title"]: m["number"] for m in get_all(f"{base}/milestones?state=all", dry)}
    for ms in data["milestones"]:
        if ms["title"] in milestones:
            print(f"  skip {ms['title']} (exists)")
            continue
        payload = {
            "title": ms["title"],
            "due_on": f"{ms['due']}T20:59:59Z",  # 23:59:59 Istanbul time
            "description": ms["description"],
        }
        created = api("POST", f"{base}/milestones", payload, dry)
        if created:
            milestones[ms["title"]] = created["number"]
        print(f"  + {ms['title']}")

    print("3/4 Issues")
    existing: dict[str, int] = {}
    for item in get_all(f"{base}/issues?state=all", dry):
        match = re.match(r"(T-\d+):", item["title"])
        if match and "pull_request" not in item:
            existing[match.group(1)] = item["number"]

    people = data["people"]
    for task in data["tasks"]:
        if task["id"] in existing:
            print(f"  skip {task['id']} (#{existing[task['id']]})")
            continue
        payload = {
            "title": f"{task['id']}: {task['title']}",
            "body": issue_body(task),
            "labels": ["type:task", f"epic:{task['epic']}", f"owner:{task['owner']}"],
            "milestone": milestones.get(task["sprint"]),
        }
        if not args.no_assign:
            owners = people.values() if task["owner"] == "ortak" else [people[task["owner"]]]
            payload["assignees"] = list(owners)
        try:
            created = api("POST", f"{base}/issues", payload, dry)
        except GhError as err:
            if "assignees" not in payload:
                raise
            print(f"  ! {task['id']}: assignee rejected, creating without it ({err})")
            payload.pop("assignees")
            created = api("POST", f"{base}/issues", payload, dry)
        if created:
            existing[task["id"]] = created["number"]
            print(f"  + {task['id']} -> #{created['number']}")

    print("4/4 Dependency links and board")
    if not dry:
        for task in data["tasks"]:
            if not task["depends"] or task["id"] not in existing:
                continue
            linked = re.sub(
                r"T-\d+",
                lambda m: (
                    f"#{existing[m.group(0)]} ({m.group(0)})"
                    if m.group(0) in existing
                    else m.group(0)
                ),
                task["depends"],
            )
            body = issue_body({**task, "depends": linked})
            api("PATCH", f"{base}/issues/{existing[task['id']]}", {"body": body}, dry)
        print("  dependencies linked")
    if args.project_owner and args.project_number:
        for tid, number in sorted(existing.items()):
            url = f"https://github.com/{repo}/issues/{number}"
            gh(
                [
                    "project",
                    "item-add",
                    str(args.project_number),
                    "--owner",
                    args.project_owner,
                    "--url",
                    url,
                ],
                dry,
            )
            print(f"  board <- {tid}")
    else:
        print("  (no --project-number given; issues not added to a board)")

    print("Done.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

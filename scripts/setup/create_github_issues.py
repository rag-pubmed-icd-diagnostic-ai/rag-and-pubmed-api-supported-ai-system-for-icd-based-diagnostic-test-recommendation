"""Create labels, sprint milestones (S0-S11) and task issues (T-01..T-32) on GitHub.

Requirements: GitHub CLI (`gh`) installed and logged in (`gh auth login`)
with write access to the repo.
To also add issues to a GitHub Projects board, the login needs the `project` scope:
    gh auth refresh -s project

Usage (from the repo root):
    python scripts/setup/create_github_issues.py --dry-run
    python scripts/setup/create_github_issues.py
    python scripts/setup/create_github_issues.py \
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


def gh(args: list[str], dry_run: bool, capture: bool = True) -> str:
    """Run a gh command. In dry-run mode, print it and return an empty string."""
    if dry_run:
        print("  [dry-run] gh " + " ".join(args))
        return ""
    result = subprocess.run(["gh", *args], capture_output=capture, text=True)
    if result.returncode != 0:
        raise RuntimeError(f"gh {' '.join(args[:3])} ... failed:\n{result.stderr.strip()}")
    return result.stdout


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
    parser.add_argument(
        "--dry-run", action="store_true", help="Print the gh commands without running them"
    )
    parser.add_argument("--no-assign", action="store_true", help="Do not set assignees")
    parser.add_argument(
        "--project-owner", help="Owner of a GitHub Projects (v2) board to add issues to"
    )
    parser.add_argument("--project-number", type=int, help="Number of that Projects board")
    args = parser.parse_args()

    data = json.loads(TASKS_FILE.read_text(encoding="utf-8"))
    repo, dry = args.repo, args.dry_run

    print("1/4 Labels")
    for label in data["labels"]:
        gh(
            [
                "label",
                "create",
                label["name"],
                "--repo",
                repo,
                "--color",
                label["color"],
                "--description",
                label["description"],
                "--force",
            ],
            dry,
        )

    print("2/4 Milestones (sprints)")
    existing_ms = set()
    if not dry:
        out = gh(
            ["api", f"repos/{repo}/milestones?state=all&per_page=100", "--jq", ".[].title"], dry
        )
        existing_ms = set(out.split())
    for ms in data["milestones"]:
        if ms["title"] in existing_ms:
            print(f"  skip {ms['title']} (exists)")
            continue
        gh(
            [
                "api",
                f"repos/{repo}/milestones",
                "-f",
                f"title={ms['title']}",
                "-f",
                f"due_on={ms['due']}T20:59:59Z",
                "-f",
                f"description={ms['description']}",
            ],
            dry,
        )

    print("3/4 Issues")
    existing: dict[str, int] = {}
    if not dry:
        out = gh(
            [
                "issue",
                "list",
                "--repo",
                repo,
                "--state",
                "all",
                "--limit",
                "500",
                "--json",
                "number,title",
            ],
            dry,
        )
        for item in json.loads(out or "[]"):
            match = re.match(r"(T-\d+):", item["title"])
            if match:
                existing[match.group(1)] = item["number"]

    people = data["people"]
    for task in data["tasks"]:
        if task["id"] in existing:
            print(f"  skip {task['id']} (#{existing[task['id']]})")
            continue
        cmd = [
            "issue",
            "create",
            "--repo",
            repo,
            "--title",
            f"{task['id']}: {task['title']}",
            "--body",
            issue_body(task),
            "--label",
            f"type:task,epic:{task['epic']},owner:{task['owner']}",
            "--milestone",
            task["sprint"],
        ]
        if not args.no_assign:
            assignees = (
                list(people.values()) if task["owner"] == "ortak" else [people[task["owner"]]]
            )
            cmd += ["--assignee", ",".join(assignees)]
        try:
            url = gh(cmd, dry).strip()
        except RuntimeError as err:
            if args.no_assign or "--assignee" not in cmd:
                raise
            print(f"  ! {task['id']}: assignee failed, retrying without it ({err})")
            idx = cmd.index("--assignee")
            url = gh(cmd[:idx] + cmd[idx + 2 :], dry).strip()
        if url:
            existing[task["id"]] = int(url.rstrip("/").split("/")[-1])
            print(f"  + {task['id']} -> {url}")

    print("4/4 Links and board")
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
            gh(["issue", "edit", str(existing[task["id"]]), "--repo", repo, "--body", body], dry)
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

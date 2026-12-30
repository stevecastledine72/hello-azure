"""Load backlog.json into GitHub Issues and a GitHub Project.

Needs: Python 3.11+, GitHub CLI signed in with project access:
    gh auth login
    gh auth refresh -s project

Preview (changes nothing):  python load_backlog.py OWNER/REPO
Create for real:            python load_backlog.py OWNER/REPO --go

Reads backlog.json from the current folder.
Safe to run again: issues are matched by title and existing ones are kept.
"""
import json
import subprocess
import sys
from pathlib import Path

def gh(*args):
    done = subprocess.run(["gh", *args], capture_output=True, text=True, encoding="utf-8")
    if done.returncode:
        sys.exit(f"gh {' '.join(args[:3])} failed:\n{done.stderr.strip()}")
    return done.stdout.strip()


def item_body(why, checks):
    lines = ["## Why", why, "", "## Done when"]
    lines += [f"- [ ] {check}" for check in checks]
    lines += ["- [ ] I can explain it aloud in two minutes", "",
              "## Record", "Result:", "Cost:", "What surprised me:"]
    return "\n".join(lines)


def load():
    data = json.loads(Path("backlog.json").read_text(encoding="utf-8"))
    stages = [(s["title"], s["goal"],
               [(i["title"], i["why"], i["done_when"]) for i in s["items"]])
              for s in data["stages"]]
    titles = [s[0] for s in stages] + [i[0] for s in stages for i in s[2]]
    repeats = sorted({t for t in titles if titles.count(t) > 1})
    if repeats:
        sys.exit("Titles must be unique. Repeated: " + ", ".join(repeats))
    return data["board"], stages


def main():
    args = [a for a in sys.argv[1:] if a != "--go"]
    go = "--go" in sys.argv
    if len(args) != 1 or args[0].count("/") != 1:
        sys.exit(__doc__)
    repo = args[0]
    board_name, stages = load()
    owner = repo.split("/")[0]
    total = sum(len(items) for _, _, items in stages)

    if not go:
        for stage, goal, items in stages:
            print(f"\n{stage}: {goal}")
            for title, _, _ in items:
                print(f"  - {title}")
        print(f"\nPreview only: {len(stages)} stages, {total} items. Add --go to create them.")
        return

    found = json.loads(gh("issue", "list", "--repo", repo, "--state", "all",
                          "--limit", "1000", "--json", "title,url"))
    existing = {i["title"]: i["url"] for i in found}
    boards = json.loads(gh("project", "list", "--owner", owner, "--limit", "100",
                           "--format", "json"))["projects"]
    board = next((b["number"] for b in boards if b["title"] == board_name), None)
    if board is None:
        board = json.loads(gh("project", "create", "--owner", owner, "--title", board_name,
                              "--format", "json"))["number"]

    for name, colour in (("stage", "5319e7"), ("item", "1d76db")):
        gh("label", "create", name, "--repo", repo, "--color", colour, "--force")

    def ensure(title, body, label):
        url = existing.get(title)
        if url is None:
            url = gh("issue", "create", "--repo", repo, "--title", title,
                     "--body", body, "--label", label).splitlines()[-1]
            existing[title] = url
            print(f"created  {title}")
        else:
            print(f"kept     {title}")
        gh("project", "item-add", str(board), "--owner", owner, "--url", url)
        return url.rsplit("/", 1)[1]

    for stage, goal, items in stages:
        parent = ensure(stage, f"**Goal:** {goal}", "stage")
        path = f"repos/{repo}/issues/{parent}/sub_issues"
        linked = {i["title"] for i in json.loads(gh("api", f"{path}?per_page=100"))}
        for title, why, checks in items:
            number = ensure(title, item_body(why, checks), "item")
            if title not in linked:
                issue_id = gh("api", f"repos/{repo}/issues/{number}", "--jq", ".id")
                gh("api", "--method", "POST", path, "-F", f"sub_issue_id={issue_id}")
    print(f"\nDone: {len(stages)} stages and {total} items are on the '{board_name}' board.")


if __name__ == "__main__":
    main()

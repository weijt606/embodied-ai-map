#!/usr/bin/env python3
"""Record today's GitHub stars for every project in data/stars.json.

The stars workflow runs this weekly, followed by build.py. Also refreshes each project's star
count and last commit date. Needs the GitHub CLI, signed in. Only public
repository totals are read; no data about the people who starred is collected.
"""
import datetime, json, pathlib, subprocess

ROOT = pathlib.Path(__file__).resolve().parent.parent
QUERY = """query($o:String!,$n:String!){repository(owner:$o,name:$n){stargazerCount
defaultBranchRef{target{... on Commit{committedDate}}}}}"""


def fetch(repo):
    owner, name = repo.split("/")
    out = subprocess.run(["gh", "api", "graphql", "-f", "query=" + QUERY, "-f", "o=" + owner, "-f", "n=" + name],
                         capture_output=True, text=True, check=True).stdout
    r = json.loads(out)["data"]["repository"]
    return r["stargazerCount"], r["defaultBranchRef"]["target"]["committedDate"][:10]


def write(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", "utf-8")


if __name__ == "__main__":
    today = datetime.datetime.now(datetime.timezone.utc).date().isoformat()
    files = sorted((ROOT / "data/projects").glob("*.json"))
    projects = [json.loads(f.read_text("utf-8")) for f in files]
    seen = [fetch(p["repo"]) for p in projects]  # fetch everything first: a failure writes nothing
    for f, p, (stars, commit) in zip(files, projects, seen):
        p["snapshot"] = {"date": today, "stars": stars, "last_commit": commit}
        write(f, p)
    path = ROOT / "data/stars.json"
    history = json.loads(path.read_text("utf-8")) if path.exists() else []
    history = [h for h in history if h["date"] != today]
    history.append({"date": today, "stars": {p["id"]: s for p, (s, _) in zip(projects, seen)}})
    write(path, sorted(history, key=lambda h: h["date"]))
    print(f"recorded {len(projects)} projects on {today}")

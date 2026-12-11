"""Offline structural checks; not behavioral validation. Run with Python 3."""
import csv
import itertools
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
def read(path):
    return (ROOT / path).read_text(encoding="utf-8").strip()

def require(condition, label):
    if not condition:
        raise SystemExit("FAIL: " + label)
    print("PASS: " + label)

def main():
    snapshot = read("skills/aisurf/references/framework.md")
    replacements = {
        "See [functional domains](domains.md) and [scenarios](../examples/scenarios.md).":
            "See the functional domains section below and the canonical repository's examples/scenarios.md.",
        "Use the [CSV assessment worksheet](../templates/assessment.csv).":
            "Use the canonical repository's templates/assessment.csv worksheet when available.",
    }
    for name in ("cube", "domains", "maturity", "flywheel"):
        path = f"docs/{name}.md"
        expected = read(path)
        for old, new in replacements.items():
            expected = expected.replace(old, new)
        marker = f"## Source: {path}\n\n"
        require(snapshot.count(marker) == 1, path + " snapshot marker")
        actual = snapshot.split(marker, 1)[1].split("\n\n---\n\n## Source:", 1)[0].strip()
        require(actual == expected, path + " snapshot parity")
    with (ROOT / "templates/assessment.csv").open(newline="", encoding="utf-8") as handle:
        rows = [(r["domain_id"], r["context_id"], r["operating_mode"]) for r in csv.DictReader(handle)]
    expected = set(itertools.product([f"D{i}" for i in range(1, 10)], "ABCDEF", [f"L{i}" for i in range(6)]))
    require(len(rows) == 324 and set(rows) == expected, "324 unique cube intersections")
    skill = read("skills/aisurf/SKILL.md")
    front = skill.split("---", 2)
    require(len(front) == 3 and not front[0] and re.search(r"^name: aisurf$", front[1], re.M), "skill name")
    desc = re.search(r"^description: (.+)$", front[1], re.M)
    require(desc is not None and 0 < len(desc.group(1)) <= 1024, "skill description")
    for link in re.findall(r"\]\((references/[^)]+)\)", skill):
        require((ROOT / "skills/aisurf" / link).is_file(), "skill reference " + link)
    require(all(x in skill for x in ("references/framework.md", "references/workflows.md")), "required references")
    cases = json.loads(read("tests/scenarios.json"))["cases"]
    require(len(cases) == 6 and {c["id"] for c in cases} == {f"B{i:02}" for i in range(1, 7)}, "six unique benchmark IDs")
    require(all(c["prompt"].strip() and len(c["criteria"]) == 3 and all(x.strip() for x in c["criteria"]) for c in cases), "benchmark prompts and criteria")
    require({c["workflow"] for c in cases} == {"assess", "design", "compare", "validate"}, "four workflows")
    print("Structural checks complete; no model behavior tested.")

if __name__ == "__main__":
    main()

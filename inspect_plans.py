"""Read archived LPG traces without invoking a planner or generating files."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent / "ForRG10"
ACTION = re.compile(r"^\s*[\d.]+:\s*\(([^)]+)\)\s*\[", re.MULTILINE)
COUNT = re.compile(r"^;\s*num\. actions:\s*(\d+)", re.MULTILINE)


def inspect_plan(path):
    content = path.read_text(encoding="utf-8")
    actions = ACTION.findall(content)
    count = COUNT.search(content)
    if not count or not actions or int(count.group(1)) != len(actions):
        raise ValueError(f"Missing or inconsistent action count in {path}")
    if not actions[-1].startswith("GOAL_"):
        raise ValueError(f"Missing terminal goal marker in {path}")
    return len(actions)


def main():
    hypotheses = (ROOT / "hyps.dat").read_text(encoding="utf-8").splitlines()
    if not hypotheses:
        raise ValueError("No hypotheses found")
    for index, hypothesis in enumerate(hypotheses, 1):
        folder = ROOT / f"goal-{index}"
        counts = [inspect_plan(p) for p in sorted(folder.glob("*.SOL"))]
        if not counts or not hypothesis.strip():
            raise ValueError(f"Missing plans or hypothesis for {folder.name}")
        print(f"{folder.name}: {len(counts)} plans, {min(counts)} to {max(counts)} steps including the goal marker")


if __name__ == "__main__":
    main()

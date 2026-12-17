# Plan recognition as planning · Archived experiment inputs

An observer sees part of a student's route across campus. Is the student going to lectures and breakfast, or to a different sequence of meetings and errands? This archive pairs possible goals with example plans, then provides historical scripts for hiding real actions and introducing distracting observations.

![A schematic route with one observation hidden or an unrelated observation added.](docs/project-overview.png)

For the same underlying goal, a recognition system can fail because it sees too few actions or because it gives an unrelated action too much weight. I would compare those conditions on the same saved plan before varying both at once.

## Inspect one example

Open [the first plan](ForRG10/goal-1/plan_d0.5_0.SOL) alongside [the two hypotheses](ForRG10/hyps.dat). The student moves from Davis Theater to Watson Theater and attends Lecture 1. Breakfast comes later. The last of the 12 entries is a synthetic goal action, which encodes the first hypothesis. Keep that marker separate when interpreting the ordinary activities.

Run `python3 inspect_plans.py` from this directory for a read-only inventory. It compares each file's action count with its LPG header and checks the terminal marker. The archive contains 23 plans for goal 1 and 20 for goal 2. This check neither invokes a planner nor estimates recognition accuracy.

<details>
<summary>Check the experimental factors and reconstruct the planning inputs</summary>

## How the experiments were built

1. [Goal preparation](addGoalActions.py) and an external LPG planner provide candidate traces. The [domain](ForRG10/domain.pddl) and [template](ForRG10/template.pddl) accompany the saved results.
2. [The RG10 generator](GenerateGroundTruth-RG10.py) uses observation percentages of 25, 50, 75 and 100, paired with 0, 1 or 2 extra observations. A partially observed plan and a plan containing spurious actions pose different problems.
3. The [original notes](Readme.txt) describe copying generated cases into the LPGD working directory before using [the LPGD generator](GenerateGroundTruth-LPGD.py). [make-pddl.py](make-pddl.py) contains the observation compilation step.

These are historical Python 2 scripts with external tools, random sampling and directory-writing operations. Work on a disposable copy if reconstructing the experiment. The plans may be nonoptimal. A successful structural check alone cannot establish that every trace satisfies its intended hypothesis.

</details>

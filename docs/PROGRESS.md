# PROGRESS.md

How progress is counted in this project, and the current checklist. Last updated: 2026-12-04 (repository head `4dfc988`). The evidence behind every status lives in `PROJECT_STATUS.md`; this file only counts it. When the two disagree, `PROJECT_STATUS.md` and the git history win, and this file must be fixed.

## Rules

1. Status terms are the ones in `AGENTS.md`: Planned, In progress, Implemented, Locally verified, CI verified, Visually accepted, Released. They are never merged.
2. A criterion is **met** when its status is Locally verified or higher. A criterion that is about a design or a document (not code) is met when the project owner has approved it in writing. A criterion that claims behavior in CI needs CI evidence.
3. A number is only ever written as "n of m criteria met", with the criteria listed below, so anyone can check it. Equal weights. If a percentage is also given, it is n divided by m, rounded down, and it is never given alone.
4. There is no overall project percentage. The criteria for work after Milestone G are not defined yet, so nothing honest can be counted. The overall picture is the list of milestone statuses in `PROJECT_STATUS.md`.
5. A file that exists is not progress. Implemented is not met. Nothing is counted without evidence recorded in `PROJECT_STATUS.md`.
6. Task level: each plan (for example the G1 plan) lists its tasks. A task is done when its tests pass locally and the change is committed; a task is verified when CI for the pushed commit is green. Report "task n of m", with the current step.

## Milestone G checklist

The criteria are copied from `ROADMAP.md` (acceptance criteria and definition of done). If the roadmap changes, change this table in the same commit.

| # | Part | Criterion | Status | Met |
|---|---|---|---|---|
| 1 | G0 | Design approved in writing by the owner and decisions recorded | Approved 2026-12-02 (`docs/G0-DESIGN.md`) | yes |
| 2 | G1 | The same input always produces the same layout | Planned | no |
| 3 | G1 | The layout is documented | Planned | no |
| 4 | G1 | Unknown or unsafe project slugs are rejected | Planned | no |
| 5 | G2 | A declared-but-missing asset fails the build with a clear message | Planned | no |
| 6 | G2 | Two assets with the same file name do not overwrite each other, and paths that escape the project folder are rejected | Planned | no |
| 7 | G2 | Only assets that are used and declared are copied | Planned | no |
| 8 | G3 | An incomplete review gives a complete package with `release_status` blocked and the reason stated | Planned | no |
| 9 | G4 | The package README states only facts the package can support | Planned | no |
| 10 | G5 | Changing, removing or adding a file after packaging is detected by the verify command | Planned | no |
| 11 | G6 | A ZIP missing a required file, or with a file that does not match its checksum, fails validation | Planned | no |
| 12 | Done | Automated tests pass locally and in CI | Planned | no |
| 13 | Done | A real package is built from `engine/examples/v03-validation/project.json`, the ZIP is extracted, and contents and checksums are verified by hand | Planned | no |
| 14 | Done | The project owner inspects the package | Planned | no |
| 15 | Done | Documentation is updated and claims nothing the code cannot support | Planned | no |
| 16 | Done | `release_status` is ready only when the release gate has passed | Planned | no |

**Milestone G: 1 of 16 criteria met (6%).** Method: rule 2 above, equal weights, as of repository head `4dfc988`.

## Active plan

G1 (`2026-12-03-g1-package-layout-plan.md`, approved by the owner on 2026-12-03): task 1 of 6 in progress (slug rules). No task is done yet.

## Reporting format

Every progress report states: the criteria count with the table row numbers behind it; what is done; what is in progress; test results (what was run, where: the assistant's own environment, the owner's computer or CI); real blockers; and the next piece of work.

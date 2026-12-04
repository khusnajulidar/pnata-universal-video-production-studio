# HANDOFF.md

How to resume work on this project. Last updated: 2026-12-03. This file is a short guide; the details live in the files it points to. When this file and `PROJECT_STATUS.md` disagree, trust `PROJECT_STATUS.md` and the git history, then fix this file.

## 1. Read these first, in this order

1. `AGENTS.md`: the absolute P'Nata policy and the working rules. Never relaxed.
2. `PROJECT_STATUS.md`: what is verified, what is not, and the known gaps.
3. `ROADMAP.md`: the plan for Milestone G and later work, and the decisions the project owner has approved.
4. `docs/G0-DESIGN.md`: the approved audit and design for Milestone G.
5. `docs/PROGRESS.md`: how progress is counted, and the current criteria checklist.
6. `engine/README.md`, `engine/V0.3_SPEC.md`, `engine/SCENE_FORMAT_V0.3.md`: how the engine works.
7. Root `README.md` and `SKILL.md`: the skill itself, its profiles and references.

## 2. Where the project stands

- Engine Milestones A to F are implemented, locally verified and CI verified; Milestone F is also visually accepted. Nothing is Released.
- The schema packaging item (decision D4) is done: the schemas live in `engine/pnata_engine/schema/` and are loaded as package resources. A CI job named `packaging` installs the package normally in a clean virtual environment and validates the starter project from another folder.
- `jsonschema` is now a core dependency, and the `packaging` job also installs without the `validation` extra and validates the starter project. `engine/build/` is covered by `.gitignore`. Evidence is in `PROJECT_STATUS.md`.
- Milestone G0 (audit and design) is done: the design in `docs/G0-DESIGN.md` was approved in writing by the project owner on 2026-12-02. No Milestone G code exists yet.
- Next actions, in order: (a) G1a, the pure package layout logic (slug rules, path rules, layout constants, manifest skeleton) with tests first; (b) G1b, a minimal `pnata-package-v3` command that creates an empty package skeleton. Each step starts from a small written plan that the owner approves before any code is written.

## 3. Before you change anything

1. Run `git branch --show-current`. The answer must be `feat/production-engine-v0.1.0`. Never work on `main`.
2. Run `git status -sb` and make sure there are no unsaved changes you did not make.
3. Work may happen from more than one computer. Run `git fetch origin` and compare with `origin/feat/production-engine-v0.1.0` before starting, and never push from a stale copy.
4. The repository `pnata-digital-projects` is a different project. Do not touch it.
5. Never force-push, and never delete files, folders or branches without explicit permission.

## 4. Setting up and running the tests (Windows CMD)

Requirements: Python 3.10 or newer (3.11 in CI; 3.14 has also been used locally), FFmpeg and FFprobe available on `PATH`. Check that the `ffmpeg` found on `PATH` is a working build by running `ffmpeg -version`; an old or broken copy earlier on `PATH` can shadow a good one.

From the folder that contains this repository:

```cmd
cd engine
python -m venv .venv
.venv\Scripts\activate
python -m pip install -e ".[validation]"
pytest -q
```

The last full local result known to the project is 73 passed (2026-12-01). Useful commands from the `engine` folder:

```cmd
pnata-capabilities
pnata-validate-v3 examples/v03-validation/project.json
pnata-render-v3 examples/v03-validation/project.json --output dist/animated-demo.mp4
```

`pnata-produce-v3` exits with code 2 while the release gate is not ready. This is expected. Render outputs go to `engine/dist/`, which git ignores. Do not delete user outputs.

A regular (non-editable) install builds an `engine/build/` folder. It is covered by `.gitignore`; do not commit it.

## 5. How to work with the project owner

- The owner is not a professional programmer and values accuracy over speed. Write to the owner in the language the owner uses (usually Indonesian); repository documents stay in English.
- Do the work yourself whenever your environment allows it: read the repository through the GitHub connector, create and edit files, run the checks your own environment can run, analyze failures and update documentation. At the start of a session, check what your environment can really do (code execution, connector read and write access, installed Python packages, network) and never claim access you lack.
- The owner's computer is reachable only through the owner. Ask for a local action only when it truly needs that computer (for example running the tests on Windows, or updating the local copy with `git pull`). Say why, give one action, put each command in its own code block with the folder and the expected output, and wait for the result. Read-only checks that do not depend on each other may be chained with `&&` in one block.
- Prepare changes yourself. Show the owner a summary of the diff and ask for approval of that specific push. After approval, push to `feat/production-engine-v0.1.0` through the GitHub connector if it allows writing. Otherwise use the owner's CMD flow: changed files as downloads with dated names, a `dir` listing of the Downloads folder before copying, `git --no-pager diff`, a local commit, the pre-push check (`git status -sb` and `git diff origin/feat/production-engine-v0.1.0 --stat`), then `git push origin feat/production-engine-v0.1.0` without `--force`. Never push to `main`, never force-push, never delete anything without permission.
- After the first push through the connector, check the commit's author and committer metadata and make sure no personal email address appears; then tell the owner to run `git pull` before touching local files again.
- Do not paste text from a rendered chat view into files: it can add stray backslashes and blank lines. Verify the result (encoding, line count, headings) before committing.
- Tests you run in your own environment are a pre-check. Results from the owner's computer and from CI are the evidence recorded in `PROJECT_STATUS.md`. Never state that a test, CI run, render or save succeeded unless you observed it. The assistant cannot open the GitHub Actions pages; the owner sends a screenshot or the log text.
- Report progress as `docs/PROGRESS.md` defines: status terms and criteria counts written "n of m", with the method. Never give a percentage without that basis, and never an overall project percentage.

## 6. Open items

- Present the G1a plan for approval, then build G1a and G1b (see section 2).
- Clarify or consolidate the two schema folders (`engine/pnata_engine/schema/` and `engine/schemas/`, the v0.1 schema) without breaking existing paths. A leftover empty `engine\schema` folder exists on the owner's main computer; do not delete it without permission.
- CI warning (seen by the owner on a green run): Node.js 20 is deprecated; `actions/checkout@v4` and `actions/setup-python@v5` target Node.js 20 but are forced to run on Node.js 24. Both jobs still pass. Decide separately whether and how to update the action versions; check the current releases first.
- Clean up intermediate files when a pipeline run fails midway.
- Remove unused imports and variables; make `release_gate` report an incomplete technical check as incomplete rather than failed.
- Confirm whether `pytest` covers the v0.1 renderer; add a CI smoke step if it does not.
- Audit the modules `PROJECT_STATUS.md` lists as not yet audited: `render_v3.py`, `audio_v3.py`, `timeline_v3.py`, `layout_v3.py`, `qc_v3_cli.py`, the bodies of the test files, and `reviews-pass.json`.
- Decide how to handle connected-script (Arabic) shaping before producing Hijaiyah content.
- Third-party skills and assets: check the license of each one, record its source, and run it through the policy in `AGENTS.md` before use. Read the scripts of any third-party skill before installing it.

## 7. Safety and privacy

- This repository is public. Never commit tokens, passwords, API keys, personal paths, personal email addresses or the reviewer's name.
- Commits use the owner's GitHub noreply address, set per repository with `git config user.name` and `git config user.email` (not globally), so that no new personal email address enters the history.
- On a shared computer, remove saved GitHub credentials and sign out when the work session ends: open Windows Credential Manager, then Windows Credentials, remove any `git:https://github.com` entry, and sign out of GitHub in the browser. Never ask for a password in chat.
- Human review is never generated automatically, and no automated check certifies religious, visual-policy or rights compliance.

## 8. Keeping this file current

Update this file when the next actions, the setup steps or the open items change. Keep it short and factual.

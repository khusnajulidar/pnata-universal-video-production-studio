# HANDOFF.md

How to resume work on this project. Last updated: 2026-11-30. This file is a short guide; the details live in the files it points to. When this file and `PROJECT_STATUS.md` disagree, trust `PROJECT_STATUS.md` and the git history, then fix this file.

## 1. Read these first, in this order

1. `AGENTS.md`: the absolute P'Nata policy and the working rules. Never relaxed.
2. `PROJECT_STATUS.md`: what is verified, what is not, and the known gaps.
3. `ROADMAP.md`: the plan for Milestone G and later work, and the decisions the project owner has approved.
4. `engine/README.md`, `engine/V0.3_SPEC.md`, `engine/SCENE_FORMAT_V0.3.md`: how the engine works.
5. Root `README.md` and `SKILL.md`: the skill itself, its profiles and references.

## 2. Where the project stands

- Engine Milestones A to F are implemented, locally verified and CI verified; Milestone F is also visually accepted. Nothing is Released.
- Milestone G (release packaging and reproducibility) is Planned. Its design is not yet approved.
- Decisions D1 to D5 in `ROADMAP.md` are approved by the project owner and guide the G0 design.
- Next actions, in order: (a) the schema packaging maintenance item (decision D4), then (b) G0, the audit and design for Milestone G, which must be presented to the project owner for approval before any G code is written.

## 3. Before you change anything

1. Run `git branch --show-current`. The answer must be `feat/production-engine-v0.1.0`. Never work on `main`.
2. Run `git status -sb` and make sure there are no unsaved changes you did not make.
3. Work may happen from more than one computer. Run `git fetch origin` and compare with `origin/feat/production-engine-v0.1.0` before starting, and never push from a stale copy.
4. The repository `pnata-digital-projects` is a different project. Do not touch it.
5. Never force-push, and never delete files, folders or branches without explicit permission.

## 4. Setting up and running the tests (Windows CMD)

Requirements: Python 3.10 or newer (3.11 has been used), FFmpeg and FFprobe available on `PATH`. Check that the `ffmpeg` found on `PATH` is a working build by running `ffmpeg -version`; an old or broken copy earlier on `PATH` can shadow a good one.

From the folder that contains this repository:

```cmd
cd engine
python -m venv .venv
.venv\Scripts\activate
python -m pip install -e ".[validation]"
pytest -q
```

The last full local result known to the project is 69 passed. Useful commands from the `engine` folder:

```cmd
pnata-capabilities
pnata-validate-v3 examples/v03-validation/project.json
pnata-render-v3 examples/v03-validation/project.json --output dist/animated-demo.mp4
```

`pnata-produce-v3` exits with code 2 while the release gate is not ready. This is expected. Render outputs go to `engine/dist/`, which git ignores. Do not delete user outputs.

## 5. How to work with the project owner

- The owner is not a professional programmer and values accuracy over speed. Write to the owner in the language the owner uses (usually Indonesian); repository documents stay in English.
- Give exact Windows CMD commands, say which folder to run them in, what they do and what output to expect. Give one step at a time when a result decides the next step, and ask for the output.
- Change one file at a time. The owner checks `git diff` before each commit. Commit locally first, and push only to `feat/production-engine-v0.1.0` after the owner approves.
- Do not paste text from a rendered chat view into files: it can add stray backslashes and blank lines. Provide files as downloads, or copy from the raw code block, and verify the result (encoding, line count, headings) before committing.
- Never state that a test, CI run, render or save succeeded unless you observed it.

## 6. Open items

- Present the G0 audit and design for approval (see `ROADMAP.md`).
- Confirm whether `pytest` covers the v0.1 renderer; add a CI smoke step if it does not.
- Audit the modules `PROJECT_STATUS.md` lists as not yet audited.
- Decide how to handle connected-script (Arabic) shaping before producing Hijaiyah content.
- Third-party skills and assets: check the license of each one, record its source, and run it through the policy in `AGENTS.md` before use. Read the scripts of any third-party skill before installing it.

## 7. Safety and privacy

- This repository is public. Never commit tokens, passwords, API keys, personal paths or personal email addresses.
- On a shared computer, remove saved GitHub credentials and sign out when the work session ends.
- Human review is never generated automatically, and no automated check certifies religious, visual-policy or rights compliance.

## 8. Keeping this file current

Update this file when the next actions, the setup steps or the open items change. Keep it short and factual.

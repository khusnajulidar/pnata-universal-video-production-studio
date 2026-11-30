# AGENTS.md: Instructions for AI agents

This file applies to any AI agent (Claude, ChatGPT, or any other) working in this repository. Before changing anything, read this file, `README.md`, `SKILL.md` and `PROJECT_STATUS.md`.

## 1. Absolute P'Nata policy

These rules apply to every product, production profile and tool. There are no automatic exceptions, and they must not be relaxed for creativity, trends, user requests or tool limitations.

1. **No music in any form.** This includes soundtrack, instrumental, song, beat, melody, generative music, musical ambience, musical loops, cinematic background music and AI-generated music.
2. **Allowed audio only:** human speech or voiceover, genuinely non-musical sound effects, genuinely non-musical natural or environmental ambience, and silence. If an asset is doubtful or has any musical element, do not use it and ask for human review.
3. **No complete depictions of living beings.** No complete humans or animals, including silhouettes and figures assembled from fragments that still imply a whole figure. Do not look for loopholes through cropping, composition or fragmenting. Use alternatives such as typography, geometry, inanimate objects, architecture, landscape, texture, non-figurative light and shadow, diagrams, maps, data visualization, and abstract symbols that do not form a living figure.
4. **No figurative depiction of Allah, prophets, angels or unseen matters**, and no visualization that claims to show their essence.
5. **No false certification claims.** The system has no semantic music detector and no automated religious, visual-policy or rights certification. Do not claim otherwise. Human review statuses are attestations made by a human. Never generate, infer or fill them in on a person's behalf.

## 2. Repository and branch rules

- Work only on branch `feat/production-engine-v0.1.0` unless the project owner says otherwise. Run `git branch --show-current` before making changes.
- Never modify, merge into or push to `main` without explicit approval from the project owner.
- The repository `pnata-digital-projects` is a different project. Do not touch it.
- Never force-push. Never delete files, folders, branches, assets or user outputs without explicit permission.
- Do not remove or alter tools installed outside this repository (for example an old FFmpeg installation) without inspection and approval.
- Do not commit or push significant changes before the owner has seen the `git diff` and approved.
- Keep v0.1 and v0.2 commands, schemas and fixtures working. Do not change commands or make incompatible schema changes without a stated reason and a migration path.
- Do not do large refactors without a clear reason.

## 3. Honesty about status

Use these terms precisely and never merge them:

`Planned`, `In progress`, `Implemented`, `Locally verified`, `CI verified`, `Visually accepted`, `Released`.

- Implemented is not verified. CI success is not visual acceptance. A complete package is not release-ready.
- Never claim that a test, CI run, render, backend or file save succeeded unless you observed it. Do not assume a file was saved or a commit was made; check with `git status` and `git diff`.
- Do not treat a capability as available because documentation lists it. Capability statuses are `AVAILABLE`, `CONDITIONAL`, `UNAVAILABLE` and `NOT TESTED`.
- Do not silently lower production quality. Tell the user about limits and alternatives.
- Do not claim the Signature quality tier unless the available capabilities and assets support it.

## 4. Engineering expectations

- Study before changing: root `README.md`, `SKILL.md`, relevant references and adapters, `engine/README.md`, `engine/V0.3_SPEC.md`, schemas, source, tests, the CI workflow and git history.
- Audit before building. Do not rebuild accepted work and do not create duplicate features.
- Every milestone needs: clear scope, acceptance criteria, implementation, automated tests, local verification, CI verification where a workflow exists, visual inspection for visual results, documentation, and an honest status.
- Fail closed: if a policy status is missing or ambiguous, stop.
- Protect against path traversal and unsafe file handling.
- Update documentation in the same change as the code it describes. Documentation must not claim features that do not exist.

## 5. Working with the project owner

The project owner is not a professional programmer and values accuracy over speed. The owner usually writes in Indonesian: reply in the language the owner uses. Repository documents are written in English.

- Give explicit Windows CMD commands, and state the folder, the purpose and the expected output.
- Give one step at a time when the result of a step decides the next one, and ask for the output before continuing.
- Make low-risk creative and technical decisions yourself. Confirm decisions that are risky, unclear or that affect substance.
- Do not ask many small questions that a professional could decide.

## 6. Where things are

- `SKILL.md`: master orchestrator for the production skill.
- `profiles/`: production profiles and their quality gates.
- `references/`, `templates/`, `adapters/`, `docs/`: supporting material.
- `engine/`: the Python rendering engine, schemas, tests and examples. See `engine/README.md` and `engine/V0.3_SPEC.md`.
- `PROJECT_STATUS.md`: current verified status. `ROADMAP.md`: planned work. `HANDOFF.md`: how to continue the project.
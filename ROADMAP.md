# ROADMAP.md

Last updated: 2026-12-03. Everything in this file is **Planned** unless `PROJECT_STATUS.md` says otherwise. Nothing here is a promise of delivery dates. Progress is expressed by the status terms in `AGENTS.md` and by the evidence in `PROJECT_STATUS.md`. Where a number is needed, `docs/PROGRESS.md` defines it: the share of a milestone's acceptance criteria that are met, always written as "n of m" together with the method. There is no overall project percentage, because the criteria for later work are not defined yet.

## Principles

- Audit before building. Do not rebuild accepted work (Milestones A to F) unless an audit finds a provable problem.
- The absolute P'Nata policy in `AGENTS.md` is never relaxed: no music in any form, no complete depiction of living beings, no figurative depiction of unseen matters.
- Human review is never generated automatically. The engine records attestations; it does not make them.
- Keep v0.1, v0.2 and v0.3 commands, schemas and fixtures working. Any schema change needs a stated reason and a migration path.
- Work in small milestones. Each one needs scope, acceptance criteria, implementation, automated tests, local verification, CI verification, visual inspection where relevant, documentation and an honest status.

## Milestone G: Release packaging and reproducibility

Goal: turn a finished production into a complete, inspectable package that another person or agent can verify and re-run.

Depends on: Milestone F (verified and visually accepted) and the schema packaging maintenance item (decision D4), which is done and recorded in `PROJECT_STATUS.md`. Requires G0 to be approved before any code is written.

### G0. Audit and design (prerequisite, no code)

Audit the existing package structure and tests, the v0.3 schema, the asset model, pipeline outputs, the QC report format, the review data model and the source/provenance model. Then present a design for approval. The design builds on decisions D1 to D5, approved by the project owner on 2026-11-30 and listed at the end of this file.

Done when: the project owner has approved the design in writing, and `PROJECT_STATUS.md` records which decisions were made.

**Done (2026-12-02):** the design is recorded in `docs/G0-DESIGN.md` and was approved in writing by the project owner. The decisions are recorded in `PROJECT_STATUS.md` (row G). No Milestone G code exists yet.

### G1. Release package structure

A consistent folder layout produced by a single command. Approved layout (G0, 2026-12-02; not yet implemented). Asset paths are preserved under `project/` so that the packaged project can be re-run from inside the package:

```text
dist/
  release/
    <project-slug>/
      video/final.mp4
      project/project.json
      project/<asset relative paths>
      reports/pipeline.qc.json
      reports/review.json
      provenance/sources.json
      manifest.json
      README.md
      SHA256SUMS.txt
  <project-slug>-release.zip
```

Acceptance: the same input always produces the same layout; the layout is documented; unknown or unsafe project slugs are rejected.

### G2. Project and asset inclusion

Package the final MP4, the project JSON and only the assets that are actually used and declared. Do not copy unused assets.

Acceptance: a declared-but-missing asset fails the build with a clear message; two assets with the same file name do not overwrite each other; paths that escape the project folder are rejected.

### G3. QC, review and provenance records

Include the pipeline QC report, the human review record, the source ledger and the rights/provenance record. Where a record has not been provided, the package says so explicitly ("not provided"). Missing information is never invented, and review attestations are never filled in by the tool.

Acceptance: an incomplete review produces `package_status` complete but `release_status` blocked, with the reason stated.

### G4. Package README

Generate a README inside each package: contents, project information, how to re-run, dependencies, and how to check the result.

Acceptance: the README states only facts that the package itself can support (for example, it does not claim a release is ready when the gate has not passed).

### G5. SHA-256 checksums

Write `SHA256SUMS.txt` for every file in the package and provide a verify command.

Acceptance: changing, removing or adding any file after packaging is detected by the verify command.

### G6. ZIP and completeness validation

Create the ZIP, then extract it to a temporary location and validate completeness and checksum consistency from the extracted copy.

Acceptance: a ZIP missing a required file, or containing a file that does not match its checksum, fails validation.

### Required tests for G

Path traversal, duplicate asset names, checksum tampering, missing assets, incomplete review, and ZIP completeness (extract and verify). Tests must run in CI on Linux as well as on the owner's Windows machine.

### Definition of done for G

All of the following, with evidence recorded in `PROJECT_STATUS.md`:

1. Automated tests pass locally and in CI.
2. A real package is built from `engine/examples/v03-validation/project.json`, the ZIP is extracted, and the contents and checksums are verified by hand.
3. The project owner inspects the package.
4. Documentation is updated and makes no claim the code cannot support.
5. `release_status` is reported as ready only when the release gate has passed. A package that is complete but not release-ready is a valid and clearly labeled outcome.

## Maintenance items (small, independent, each with its own test)

These come from the known gaps in `PROJECT_STATUS.md`. They are not bundled with large changes.

- **Done (decision D4):** the schema files are declared as package data so a non-editable install can find them, with tests and a CI job that installs the package normally. Evidence is in `PROJECT_STATUS.md` (row D4).
- Clarify or consolidate the two schema folders (`engine/pnata_engine/schema/` and `engine/schemas/`) without breaking existing paths.
- **Done:** `engine/build/` (created by a regular `pip install ./engine`) is covered by `.gitignore` (commit `afcdeb0`).
- **Done:** `jsonschema` is a core dependency (commit `7c3378d`), because `scene_v3.py` imports it at module level, and the CI job `packaging` now also installs the package without the `validation` extra and validates the starter project (commit `2551616`). Evidence is in `PROJECT_STATUS.md` (known gap 8).
- Clean up intermediate files when a pipeline run fails midway.
- Remove unused imports and variables; make `release_gate` report an incomplete technical check as incomplete rather than failed.
- Confirm whether `pytest` covers the v0.1 renderer; add a CI smoke step for it if not.

## After Milestone G: capability audit, then milestones from real gaps

Milestone G does not mean the product is finished. After G, run a full capability audit (including `pnata-capabilities`) and order the work below by actual need and by what the runtime really supports. The order is not fixed yet.

1. **Rendering capability.** Candidates: video footage layers, video trimming, image sequences, advanced transitions, motion paths, camera-like movement, masking, color management, multi-scene continuity. Also proper shaping of connected scripts such as Arabic (needed for Hijaiyah content), which the current Pillow setup does not guarantee. Prioritize by what production profiles need.
2. **Audio production.** Candidates: voiceover integration, TTS adapters where available, audio asset review, sound-effect placement, ambience, dialogue clarity, mixing quality, audio/video sync, loudness measurement and audio QC. All of it stays inside the no-music policy.
3. **Creative production orchestration.** Connect brief, research, script, storyboard, asset planning, production profiles, timeline and rendering, and preserve decisions so work can stop and resume without losing approved assets.
4. **Agent and tool integration.** Adapters and documentation so the skill can be used by different AI agents and platforms, without assuming they have the same abilities.
5. **Full workflow testing.** Real example projects for each profile (motion graphics, cinematic, educational, documentary, promotional, social media, presentation, hybrid), each tested with capabilities that actually exist. No profile is described as fully supported until it has a tested example.
6. **Product usability.** A user can start a new project, resume an old one, revise the brief, replace assets, request revisions, see production status, re-render, inspect reports and receive the final package, as a studio and not only a set of command-line tools.

For each item, the first step is an audit and a short design for approval, followed by milestones with acceptance criteria, tests and a definition of done.

## Readiness for practical use

The studio is ready for practical use when, for at least one production profile and using only capabilities that are actually available, a user can go from brief to a verified final package, with human reviews recorded and bound to the delivered video, reproducibly and with documentation that matches reality. This is a checklist, not a percentage.

## Decisions approved by the project owner (2026-11-30)

These decisions were approved as proposals. They guide the G0 design. D1, D2, D3 and D5 are not implemented yet; D4 is done (see `PROJECT_STATUS.md`).

- **D1. Review record format.** Approved: a review record with reviewer name, date, notes, the status of each of the seven review items, and the SHA-256 of the reviewed video. The existing plain `reviews.json` stays supported for technical smoke tests, but a package built from it is labeled "review not bound to video" and cannot be reported as release-ready.
- **D2. Provenance and source ledger.** Approved: a separate `sources.json` keyed by asset id, with origin description, license or rights basis and SHA-256, where every missing field is shown as "not provided". Existing projects keep working unchanged.
- **D3. Package naming and location.** Approved: `dist/release/<project-slug>/`, with the slug derived from the project title and with collision handling.
- **D4. Schema packaging.** Approved: done as a separate maintenance item before Milestone G, with its own test, because package reproducibility depends on it. Done: see `PROJECT_STATUS.md` (row D4).
- **D5. Status values.** Approved: `package_status` is one of complete, incomplete or failed; `release_status` is one of ready or blocked, and ready requires the release gate to pass.

## G0 design decisions approved by the project owner (2026-12-02)

The design in `docs/G0-DESIGN.md` was approved with its eight decisions (section 7 of that file): decisions 1 to 6 and 8 were accepted as recommended. Decision 7, the reviewer name used in review records, was chosen by the owner and is deliberately not recorded in the repository.

# PROJECT_STATUS.md

Last verified: 2026-11-30. Branch: `feat/production-engine-v0.1.0`. Verified against commit `1130ec6` (documentation sync). `main` is at `ca360a8` (initial v0.1.0 commit) and has not been modified; there are no pull requests.

Status terms (see `AGENTS.md`): Planned, In progress, Implemented, Locally verified, CI verified, Visually accepted, Released. Nothing in this repository is Released.

## How this was verified

- Repository structure, documentation, the CI workflow `.github/workflows/engine-tests.yml` and the key modules `scene_v3.py`, `pipeline_v3.py`, `qc_v3.py`, `layout_v3.py` and `pipeline_v3_cli.py` were read on GitHub during an audit on 2026-11-30.
- Test counts and CI run numbers below come from the project owner's local runs and the project handover notes. The audit did not run the tests itself.
- The project owner confirmed that the CI runs for commit `9bfc08f` (run 46071079898) and for the documentation commits `a21aa63` and `1130ec6` succeeded.
- Last known full local test result: 69 passed (owner, at `9bfc08f`). Later commits changed documentation and `.gitignore` only.

## Milestone status

| Milestone | Scope | Status | Evidence |
|---|---|---|---|
| v0.1 | Static typography renderer (`pnata-render`) | Implemented | Fixture `engine/examples/minimal`; not run as a smoke step in the CI workflow (whether `pytest` covers it was not audited) |
| v0.2 | Animated 2D renderer (`pnata-render-v2`) | Implemented | Fixture `engine/examples/v02-motion`; rendered and probed by a CI smoke step |
| A | v0.3 schema and validation | Locally verified, CI verified | 21 tests; CI run 45899621794 (recorded in project notes) |
| B | Typography and image layout | Locally verified | 30 tests; covered by later full-suite CI runs |
| C | Timeline and captions | Locally verified, CI verified | 39 tests; CI run 46032124189 (recorded) |
| D | Reviewed audio | Locally verified, CI verified | 52 tests; CI run 46033593603 (recorded) |
| E | Technical QC and release gate | Locally verified, CI verified | 63 tests; CI run 46034549940 (recorded) |
| F | End-to-end pipeline (`pnata-render-v3`, `pnata-produce-v3`) | Locally verified, CI verified, Visually accepted | 69 tests; CI run 46071079898; owner accepted the 6 s, 720x1280, 24 FPS render of `examples/v03-validation/project.json` |
| G | Release packaging and reproducibility | Planned | Design not yet approved; see `ROADMAP.md` |

## What the engine is and is not

- It is a Pillow raster 2D compositor with FFmpeg encoding, strict project validation, timed captions, reviewed non-musical audio mixing and muxing, technical QC and a human-gated release check.
- It is not a nonlinear editor, footage editor, 3D renderer or semantic media classifier. There are no video footage layers, no TTS integration and no loudness or true-peak analysis.
- It does not detect music, does not certify visual or religious policy compliance, and does not verify rights. Human review is mandatory and must never be generated automatically.
- `pnata-produce-v3` exits with code 2 while the release gate is not ready. This is expected behavior.
- Release packaging (a complete package with project, assets, reports, provenance and checksums) does not exist yet.
- Production profiles in `profiles/` are written guidance. `engine/examples/` contains no example projects for the other profiles (cinematic, documentary, educational, promotional, social, presentation, hybrid), so none of them should be described as fully supported.

## Known gaps and risks

These come from reading the code and have not been proven by tests. They need decisions before or during Milestone G.

1. **Review records are not bound to a file.** The release gate accepts seven plain `pass` strings with no reviewer name, date, notes or checksum of the reviewed video, so a review could be reused for a different render. `engine/examples/v03-validation/reviews-pass.json` is a test fixture, not a real review, and is used by the CI smoke test.
2. **Asset provenance is thin.** Assets carry only `rights_status` and `policy_reviewed`. There are no source, license or checksum fields, which a source ledger would need.
3. **Schema files are not packaged.** `scene_v3.py` loads the schema from the source tree (`engine/schema/`) and `pyproject.toml` does not declare it as package data. Editable installs and in-repo runs work; a non-editable install may fail to find the schema (not tested).
4. **Font coverage.** Font lookup tries caller paths, Arial, DejaVu Sans and Liberation Sans, then Pillow's default font. Glyph coverage and complex-script shaping (for example connected Arabic letters) are not guaranteed, which matters for Hijaiyah content.
5. **Two similarly named schema folders.** `engine/schema/` holds the v0.2 and v0.3 schemas; `engine/schemas/` holds the older v0.1 project schema.
6. **Minor code notes:** an unused `shutil` import in `pipeline_v3.py`; an unused variable in `qc_v3.py`; intermediate files (`.video-only.mp4`, `.mix.wav`) are not cleaned up when a run fails midway; `release_gate` reports `technical_status: "fail"` even when technical QC was incomplete.

## Not yet audited

`render_v3.py`, `audio_v3.py`, `timeline_v3.py`, the test files, `SKILL.md`, `references/`, `templates/` and `adapters/` have not been reviewed line by line. The runtime capability detector (`pnata-capabilities`) has not been run in this audit.

## Maintaining this file

Update this file in the same change as any milestone or status change. Record evidence (test counts, CI run numbers, commit SHAs) and never upgrade a status without it.

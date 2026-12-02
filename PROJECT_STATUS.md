# PROJECT_STATUS.md

Last verified: 2026-12-03 (schema packaging evidence, the `jsonschema` dependency fix and their CI runs; everything else was last audited on 2026-11-30). Branch: `feat/production-engine-v0.1.0`. Code evidence recorded against commit `c33f70d` (CI packaging job); the CI run reviewed on 2026-12-02 is for `3026725`, which changes documentation only on top of `c33f70d`. `main` is at `ca360a8` (initial v0.1.0 commit) and has not been modified; there are no pull requests.

Status terms (see `AGENTS.md`): Planned, In progress, Implemented, Locally verified, CI verified, Visually accepted, Released. Nothing in this repository is Released.

## How this was verified

- Repository structure, documentation, the CI workflow `.github/workflows/engine-tests.yml` and the key modules `scene_v3.py`, `pipeline_v3.py`, `qc_v3.py`, `layout_v3.py` and `pipeline_v3_cli.py` were read on GitHub during an audit on 2026-11-30.
- Test counts and CI run numbers for Milestones A to F come from the project owner's local runs and the project handover notes. The audit did not run the tests itself.
- The project owner confirmed that the CI runs for commit `9bfc08f` (run 46071079898) and for the documentation commits `a21aa63` and `1130ec6` succeeded.
- The project owner reported that CI succeeded for commits `7762e2b`, `6b91e1c` and `6784536`, and that the GitHub commit status of `c33f70d` is Success. The logs of the individual jobs of `c33f70d` itself were not reviewed.
- The schema packaging evidence (the D4 row below) was observed in command output pasted by the owner on 2026-12-01, on a Windows computer with Python 3.14.6 and FFmpeg 9.1.
- On 2026-12-02 the owner reported the CI run for commit `3026725` (run 46799234832) as Success, and a screenshot of the run shows both jobs, `test` and `packaging`, green. `3026725` changes only `HANDOFF.md`, `PROJECT_STATUS.md` and `ROADMAP.md` relative to `c33f70d`, so the code and tests under CI are the same as at `c33f70d`. The owner pasted these lines from the `packaging` job log: `pnata_engine` was loaded from the `site-packages` folder of the clean virtual environment under Python 3.11 on Linux, and `scene-project-v0.2.schema.json` and `scene-project-v0.3.schema.json` were both found. In the step "Validate the starter project from another folder", `pnata-validate-v3` was run from the clean virtual environment on `engine/examples/v03-validation/project.json` and printed `VALID: P'Nata v0.3 animated visual validation (6s)`, followed by the note that no rendering was performed and that human visual/audio review is still required (screenshot of the log, 2026-12-02). A screenshot of the `test` job log (also 2026-12-02) shows that the job succeeded and that its steps "Validate v0.3 starter project" (`VALID:` line printed), "Run v0.3 end-to-end production smoke fixture" (`pipeline_status` complete, `technical_status` pass, `release_status` ready) and "Render v0.2 smoke fixture" (720x1280, 24 fps) ran. The `release_status` of ready there comes from the fixture `reviews-pass.json`, which is a test fixture and not a real human review (see Known gaps, item 1), so it is not evidence of release readiness. The owner then pasted the full text log of the `test` job: the checkout was commit `3026725881eebf0e8c3cd6b074918d1a0a874a76`, Python 3.11 was used on Linux, and the step `pytest -q` printed `73 passed in 14.79s`.
- On 2026-12-03 the owner reported the CI run #44 for commit `b3c8d34` (documentation changes only) as Success with both jobs, `test` and `packaging`, green (screenshot of the run summary). On the same day the owner showed on a Windows computer with Python 3.11 that a plain `pip install` of `./engine` in a clean virtual environment, without the `validation` extra, made `pnata-validate-v3` fail with `ModuleNotFoundError: No module named 'jsonschema'`, and that with the changed `pyproject.toml` the same command printed `VALID: P'Nata v0.3 animated visual validation (6s)`. A screenshot of the `packaging` job log of the CI run that contains commit `2551616` (identified by its two new steps; the run number was not seen) shows that the job succeeded, that the step "Install with core dependencies only" installed `jsonschema-4.26.0` together with Pillow, and that the step "Validate the starter project using core dependencies only" printed the `VALID:` line. The `test` job of that run is shown green in the sidebar; its log was not reviewed.
- Last known full local test result: 73 passed (owner, 2026-12-01, at `c33f70d`): the 69 earlier tests plus 4 new schema packaging tests. Last known CI test result: 73 passed (run 46799234832, commit `3026725`, Linux, Python 3.11, 2026-12-02).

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
| D4 | Schema packaging fix (maintenance item before Milestone G) | Locally verified, CI verified | Before the fix, `pnata-validate-v3` failed on a regular install with FileNotFoundError (owner report). Commit `6784536` moved the v0.2 and v0.3 schemas to `engine/pnata_engine/schema/`, declared them as package data in `pyproject.toml` and made `scene_v3.py` load them through `importlib.resources` with a clear error. Commit `5e8e7f0` added 4 tests (`engine/tests/test_schema_packaging.py`). Commit `c33f70d` added the CI job `packaging`. Local, 2026-12-01: 73 tests passed; a regular (non-editable) install in a clean virtual environment loaded `pnata_engine` from `site-packages`, found both schemas, and `pnata-validate-v3` returned VALID when run from another folder. CI: success reported for `6784536`; commit status Success reported for `c33f70d`; on 2026-12-02 the run for `3026725` (run 46799234832, documentation-only change on top of `c33f70d`) succeeded with both jobs green, and the `packaging` job log shows Linux, Python 3.11, `pnata_engine` loaded from `site-packages` and both schemas found (see "How this was verified" for what was and was not reviewed) |
| G | Release packaging and reproducibility | Planned | G0 design approved in writing by the owner on 2026-12-02 (`docs/G0-DESIGN.md`; decisions 1 to 6 and 8 accepted as recommended; decision 7, the reviewer name, chosen by the owner and not recorded in the repository). No Milestone G code exists yet; see `ROADMAP.md` |

## What the engine is and is not

- It is a Pillow raster 2D compositor with FFmpeg encoding, strict project validation, timed captions, reviewed non-musical audio mixing and muxing, technical QC and a human-gated release check.
- It is not a nonlinear editor, footage editor, 3D renderer or semantic media classifier. There are no video footage layers, no TTS integration and no loudness or true-peak analysis.
- It does not detect music, does not certify visual or religious policy compliance, and does not verify rights. Human review is mandatory and must never be generated automatically.
- `pnata-produce-v3` exits with code 2 while the release gate is not ready. This is expected behavior.
- Release packaging (a complete package with project, assets, reports, provenance and checksums) does not exist yet.
- Production profiles in `profiles/` are written guidance. `engine/examples/` contains no example projects for the other profiles (cinematic, documentary, educational, promotional, social, presentation, hybrid), so none of them should be described as fully supported.

## Known gaps and risks

These come from reading the code and have not been proven by tests, except where an item says it is resolved. They need decisions before or during Milestone G.

1. **Review records are not bound to a file.** The release gate accepts seven plain `pass` strings with no reviewer name, date, notes or checksum of the reviewed video, so a review could be reused for a different render. `engine/examples/v03-validation/reviews-pass.json` is a test fixture, not a real review, and is used by the CI smoke test.
2. **Asset provenance is thin.** Assets carry only `rights_status` and `policy_reviewed`. There are no source, license or checksum fields, which a source ledger would need.
3. **Schema packaging (resolved, decision D4).** The schema files were not packaged, and a regular install could not find them. Fixed in `6784536`; see the D4 row above. Links in `README.md`, `engine/README.md` and `engine/ARCHITECTURE.md` were updated in `e865f2a`, `ea2b158` and `9ea3989`. The `packaging` CI job now installs the package normally in a clean virtual environment and validates the starter project from another folder.
4. **Font coverage.** Font lookup tries caller paths, Arial, DejaVu Sans and Liberation Sans, then Pillow's default font. Glyph coverage and complex-script shaping (for example connected Arabic letters) are not guaranteed, which matters for Hijaiyah content.
5. **Two similarly named schema folders.** `engine/pnata_engine/schema/` now holds the v0.2 and v0.3 schemas (moved in `6784536`); `engine/schemas/` holds the older v0.1 project schema. They are not consolidated yet.
6. **Minor code notes:** an unused `shutil` import in `pipeline_v3.py`; an unused variable in `qc_v3.py`; intermediate files (`.video-only.mp4`, `.mix.wav`) are not cleaned up when a run fails midway; `release_gate` reports `technical_status: "fail"` even when technical QC was incomplete; `engine/build/`, created by a regular `pip install ./engine`, was added to `.gitignore` in `afcdeb0`.
7. **CI warning.** Both CI jobs show an annotation (2026-12-02) that Node.js 20 is deprecated and that `actions/checkout@v4` and `actions/setup-python@v5` are being forced to run on Node.js 24. It is not a failure. The workflow needs a check of the newer action versions at some point; this has not been investigated.
8. **`jsonschema` was declared optional but is needed at runtime (resolved).** `pyproject.toml` listed only `Pillow` as a core dependency and `jsonschema` in the optional `validation` extra, while `scene_v3.py` imports `jsonschema` at module level, so a plain `pip install ./engine` could not run `pnata-validate-v3`. Found in the G0 audit on 2026-12-02 by reading the code, and proven by the owner on 2026-12-03 (see "How this was verified"). Fixed in `7c3378d` by making `jsonschema>=4.20` a core dependency; the `validation` extra is unchanged. Commit `2551616` added two steps to the CI job `packaging` that install without extras and validate the starter project, so this cannot return unnoticed.

## Not yet audited

`render_v3.py`, `audio_v3.py`, `timeline_v3.py`, the test files (except the new `test_schema_packaging.py`, which was reviewed when it was added), `SKILL.md`, `references/`, `templates/` and `adapters/` have not been reviewed line by line. The runtime capability detector (`pnata-capabilities`) has not been run in this audit.

## Maintaining this file

Update this file in the same change as any milestone or status change. Record evidence (test counts, CI run numbers, commit SHAs) and never upgrade a status without it.

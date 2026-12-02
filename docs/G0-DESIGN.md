# G0: Audit and design for Milestone G (release packaging)

Status: **Approved in writing by the project owner on 2026-12-02** (all recommendations in section 7 accepted; see the end of section 7). No code has been written yet. Per `ROADMAP.md`, G0 is done when the owner has approved the design in writing and `PROJECT_STATUS.md` records the decisions; recording them in `PROJECT_STATUS.md` is a separate step.

Audit date: 2026-12-02. Branch `feat/production-engine-v0.1.0`, head `320e567`. All reading was done on GitHub; nothing was run. Findings below come from reading code and are **not proven by tests** unless stated.

## 1. What was read, and what was not

Read: `engine/pyproject.toml`, `scene_v3.py`, the v0.3 schema, `pipeline_v3.py`, `pipeline_v3_cli.py`, `qc_v3.py`, `examples/v03-validation/project.json`, the CI workflow, and the file lists of `engine/pnata_engine/`, `engine/tests/` and `examples/v03-validation/`.

Not read in this audit: `render_v3.py`, `audio_v3.py`, `timeline_v3.py`, `layout_v3.py`, `qc_v3_cli.py`, the bodies of the test files, and the body of `reviews-pass.json` (only its size, 204 bytes, was seen). Anything about them below is not claimed.

## 2. What exists today (facts from the code)

- **Project file.** One JSON file, version `0.3`. Each asset has `id`, `path` (relative to the folder of the project file), `media_type` (image, audio, video, font), `source` (free text, required), `rights_status` (the schema only allows `cleared`), `policy_reviewed` (only `true`), and for audio an `audio_category`. The asset object does not allow extra fields, so a checksum or license field cannot be added without a schema change.
- **Validation.** Asset paths must resolve inside the project folder and the file must exist; duplicate asset ids, scene ids, layer ids and audio track ids are rejected. Nothing detects assets that are declared but never used, or two asset ids pointing to the same file.
- **Pipeline.** `produce_project` validates, renders, mixes audio, runs technical QC and the release gate, and writes one report next to the video (`<output>.qc.json` by default). The report contains absolute paths (`project`, `output`, and `technical_qc.probe.file`) and a `created_at` timestamp.
- **Release gate.** Seven review keys (content_accuracy, rights_and_provenance, visual_policy, audio_policy, visual_quality, audio_quality, final_playback), each `pass`, `fail` or `pending`. There is no reviewer, date, notes, or checksum of the reviewed video.
- **CLI.** `pnata-produce-v3` exits with code 2 unless the pipeline is complete and the gate says ready.
- **Starter project.** `examples/v03-validation/project.json` has `assets: []` and `audio_tracks: []`. It cannot exercise asset inclusion, duplicate names or provenance. Those need test fixtures that create temporary assets.
- **Installation.** `pyproject.toml` lists only `Pillow` as a core dependency; `jsonschema` is in the optional extra `validation`. `scene_v3.py` imports `jsonschema` at module level. CI always installs with `[validation]`.

## 3. Findings that shape the design

1. **The layout proposed in `ROADMAP.md` cannot be re-run as written.** It puts `project/project.json` and `assets/` side by side, but asset paths in the project file are relative to the project file, so `assets/x.png` would resolve to `project/assets/x.png`, which does not exist. Rewriting paths would change the project bytes and break the "original project" checksum.
2. **Reports contain local absolute paths and a timestamp.** Copying them unchanged into a package meant to be shared would leak local folder names and make report bytes differ on every run.
3. **Byte-identical re-rendering cannot be promised.** The timestamp, and the encoder, may vary between runs (not tested). The honest promise is: same input gives the same layout and file list, and checksums prove the package was not altered after it was built.
4. **`jsonschema` is a runtime need but declared optional.** A plain `pip install ./engine` without the extra probably cannot run `pnata-validate-v3` (not tested). A package README that tells another person how to re-run must not hide this.
5. **No review is bound to a video** (known gap 1). D1 fixes this by recording the SHA-256 of the reviewed video.
6. **Asset `source` already exists** as free text. It can seed the source ledger (D2) as "declared source", while license or rights basis and SHA-256 come from `sources.json`.
7. **CI runs on Linux only.** The owner uses Windows. Path rules (backslashes, drive letters, reserved names such as `con` and `nul`, case-insensitive collisions) must be tested with pure path logic so they run on Linux in CI.

## 4. Proposed design (builds on approved D1 to D5)

### 4.1 Command and inputs
A new command `pnata-package-v3` that **packages finished outputs; it does not render**. Inputs: the project file, the final video, the pipeline report from `pnata-produce-v3`, an optional review record (D1) and an optional `sources.json` (D2). Output root defaults to `./dist/release`, changeable with `--out-dir`. A second command `pnata-verify-package` checks a package folder or ZIP.

### 4.2 Layout (changed from the ROADMAP proposal because of finding 1)
```text
dist/release/<project-slug>/
  video/final.mp4
  project/project.json          (byte-for-byte copy of the original)
  project/<asset relative paths> (used assets only, relative paths preserved)
  reports/pipeline.qc.json      (copy with absolute paths made relative; see 4.5)
  reports/review.json
  provenance/sources.json
  manifest.json                 (package_status, release_status, reasons, file list)
  README.md
  SHA256SUMS.txt
dist/<project-slug>-release.zip
```
With this layout, `pnata-produce-v3 project/project.json` works from inside the package.

### 4.3 Slug rules (D3)
Derived from the project title: Unicode normalized, lowercase, only `a-z`, `0-9` and `-`, repeated separators collapsed, at most 64 characters. The starter title becomes `p-nata-v0-3-animated-visual-validation`. Reject an empty result, Windows reserved names, and any slug containing path separators or `..`; allow an explicit `--slug` checked by the same rules. On collision, never overwrite: use the next free suffix (`-2`, `-3`) and print the final path.

### 4.4 Asset inclusion (G2)
Used assets = assets referenced by image layers, font fields and audio tracks. Only used assets are copied, with their relative paths preserved (so same file names in different folders cannot collide). Two ids pointing to the same file are copied once. Reject at build time: a declared-but-missing asset, a path that escapes the project folder after normalization (checked again on the output side), absolute paths, drive letters, and paths that collide when compared case-insensitively. Declared-but-unused assets are not copied and are listed in `manifest.json`.

### 4.5 Records (G3)
- **Review record (D1).** New file format `review-record-v1`: reviewer name, date, notes, the seven items, and `video_sha256`. A JSON schema for it ships inside `pnata_engine/schema/`. The tool recomputes the SHA-256 of the packaged video; a mismatch means "review not bound to this video" and blocks release. The old plain `reviews.json` is still accepted and labeled "review not bound to video"; it can never give `ready`. A missing review is written as "not provided". The tool never fills in or changes review values.
- **Source ledger (D2).** `sources.json` keyed by asset id with `origin_description`, `license_or_rights_basis`, `sha256`. The tool computes `sha256` itself and compares it with a provided value. Every missing field is the literal text "not provided". The asset's `source` text from the project is copied as `declared_source`.
- **Pipeline report.** Copied with absolute paths replaced by package-relative paths; `manifest.json` states that this was done and records the SHA-256 of the original report. The gate is re-evaluated by the packager from the review record and the technical report instead of trusting the stored gate.

### 4.6 Statuses (D5)
- `package_status`: `complete` (all required files written and the extract-and-verify step passed), `incomplete` (a package was written but verification found a missing or mismatching file), `failed` (the build stopped; partial output is removed, exit code 1).
- `release_status`: `ready` only when technical QC passed, all seven reviews are `pass`, the review is bound to this video, and no included asset has "not provided" for origin or license; otherwise `blocked`, with every reason listed in `manifest.json` and the README.
- A package that is complete but blocked is a valid, clearly labeled outcome.

### 4.7 README, checksums, ZIP (G4 to G6)
- **README** is generated and states only facts the package supports: title, duration, resolution, file count, both statuses with reasons, how to verify, and how to re-run (Python and FFmpeg requirements, the engine version recorded in the report, and the `[validation]` install note). It does not claim identical re-render output and does not claim readiness unless the gate passed.
- **SHA256SUMS.txt** in standard `sha256sum` format, UTF-8, LF, forward slashes, sorted by path, listing every file except itself. `pnata-verify-package` reports changed, missing and extra files. Limit: checksums detect accidental or careless changes, not a deliberate attacker who rewrites both files; there is no signature.
- **ZIP** with sorted entries and a fixed timestamp, stored under `<slug>-release.zip`. After creation the tool extracts it to a temporary folder (rejecting any entry with an absolute path or `..`) and runs the same verification on the extracted copy.

## 5. Proposed order of work
0. Maintenance first, each with its own test: add `engine/build/` to `.gitignore`; move `jsonschema` into the core dependencies and add a CI check that installs without the extra and validates the starter project.
1. G1 layout, slug rules and the manifest, with tests for slugs and layout determinism.
2. G2 asset inclusion with the path, duplicate and missing-asset tests.
3. G3 review record schema, source ledger, report path cleanup, status logic.
4. G4 README generator, G5 checksums and verify command, G6 ZIP and extract-and-verify.
Required tests (all must run in CI on Linux): path traversal, duplicate asset names, case-insensitive collisions, Windows reserved names, checksum tampering (changed, removed, added file), missing assets, incomplete review, review bound to a different video, no absolute paths in the packaged report, ZIP completeness.

Definition of done is unchanged from `ROADMAP.md`, including a real package built from `examples/v03-validation/project.json`, extracted and checked by hand, and inspected by the owner.

## 6. Out of scope for Milestone G
Digital signatures, promising byte-identical re-render, bundling the engine into the package, changing the v0.3 asset schema, any automatic review or music or policy detection, and the capability work listed after Milestone G in `ROADMAP.md`.

## 7. Decisions requested from the project owner
| # | Question | Recommendation |
|---|---|---|
| 1 | Packager takes finished video and report (A), or runs the whole pipeline itself (B)? | A |
| 2 | Change the layout so assets sit under `project/` (finding 1)? | Yes |
| 3 | Store the pipeline report with absolute paths made relative (original hash recorded)? | Yes |
| 4 | Slug collision: never overwrite and add `-2`, `-3`? | Yes |
| 5 | Block release when an included asset has "not provided" origin or license? | Yes |
| 6 | Do the `jsonschema` core-dependency fix first, as its own change? | Yes |
| 7 | Reviewer name goes into a package that may be public: the owner decides which name or handle to use. | Owner's choice |
| 8 | Are the meanings of `complete`, `incomplete` and `failed` in 4.6 acceptable? | Yes |

Decisions recorded on 2026-12-02: the owner accepted the recommendations for decisions 1 to 6 and 8. For decision 7, the owner chose the reviewer name to be used in review records; it is deliberately not written in this public document. Code for Milestone G may now start with the maintenance items in section 5, step 0.

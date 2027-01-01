# Changelog
<a id="top"></a>

All notable changes to **Bijux GNSS** are documented in this file.
This project adheres to [Semantic Versioning](https://semver.org) and the
[Keep a Changelog](https://keepachangelog.com/en/1.0.0/) format.

---

## Unreleased

### [#189](https://github.com/bijux/bijux-gnss/pull/189) — GNSS publication route verification

- Require the selected navigation and core deep links to match the admitted bundle, search index and sitemap.
- Adopt the accepted standards revision that preserves the selected UI source evidence during verification.
- Keep the live deployment and supported recovery route pending their separate verification.

### [#188](https://github.com/bijux/bijux-gnss/pull/188) — publish through the UI-owned workflow

- Select the accepted UI source for documentation publication and source capture.
- Refresh the generated workflow and shared components from accepted Std `595d0b2af6ababe0d76e8f5ac73834dfc5921224`.
- Hosted reusable-workflow execution and deployment remain unverified.

### [#187](https://github.com/bijux/bijux-gnss/pull/187) — retained UI source verification

- Adopt accepted UI `b430c5cfde672e3c6cbf3be082297d00f38c2738` and refresh projection provenance.
- Verify the retained source offline after authenticated materialization; publication still requires online verification.

### [#186](https://github.com/bijux/bijux-gnss/pull/186) — restore current-head review checks

- Adopt accepted Std `29f34aa70f2c8500127cd5b3e27f457f651e0530` for review and reporting.
- Verify generated governance and checksums; the new review producer requires post-merge verification.

### [#185](https://github.com/bijux/bijux-gnss/pull/185) — use UI-owned documentation sources

- Materialize the pinned UI source for local documentation commands and publication.
- Consume accepted Std `6fda9837415a5faa236382e172e82be6af928546` and remove the redundant vendored UI tree.
- Verify the strict documentation build and shared standards checks locally.

### [#183](https://github.com/bijux/bijux-gnss/pull/183) — publish documentation from UI

- Select the accepted UI v1 renderer for GNSS documentation publication.
- Refresh shared standards while retaining the historical documentation source pin.
- Qualify the GNSS documentation build and publication checks without deployment.

### [#184](https://github.com/bijux/bijux-gnss/pull/184) — shared workflow dependency standards

- Consume accepted Std workflow and runtime components, including Ruby Setup v1.353.0.
- Preserve the separately pinned documentation standard.

### [#182](https://github.com/bijux/bijux-gnss/pull/182) — Rust schema and error dependencies

- Update `jsonschema` to 0.67.0 and `thiserror` to 2.0.27 in the locked workspace graph.
- Verify workspace compilation with the repository-pinned Rust toolchain; GitHub checks remain in progress.

### [#181](https://github.com/bijux/bijux-gnss/pull/181) — shared dependency standards

- Adopt accepted Std `85c95e0f936d10bfec6962a1cc756dfcbcf99388` for the existing documentation and Rust capabilities, including updated shared action dependencies.
- Refresh generated governance, both source pins and managed checksums; GitHub validation remains in progress.

### [#176](https://github.com/bijux/bijux-gnss/pull/176) — standards and dependency adoption

- Adopt accepted GitHub Std revision `0721b9104440e8df231d24d854c225fffd0a19ae` for shared runtime, governance and documentation assets, including current diagram and action dependencies.
- Refresh the Rust workspace dependency proposals, including `walkdir`, `jsonschema`, `serde_json` and `url`, and remove unused unmaintained YAML dependencies; post-merge advisory readback remains pending.

### Changed

- Qualify TOML 1.2.0 parser and writer dependencies and consume accepted Ruby
  and GitHub release action pins from the canonical shared standards while
  preserving the independent documentation source ([#149](https://github.com/bijux/bijux-gnss/pull/149)).
- Resolve the test filesystem dependency to Rustix 1.1.6, removing the
  extended-attribute buffer unsoundness advisory RUSTSEC-2026-0486 ([#149](https://github.com/bijux/bijux-gnss/pull/149)).

- Consume accepted Ruby and uv workflow action pins and filtered full-history
  checkouts while preserving the frozen documentation publication source.

- Require the patched Tokio runtime with corrected asynchronous descriptor safety.

- Patch Rustls certificate validation, WebPKI verification and platform trust roots.

- Qualify current JSON Schema, Schemars, property-testing and Rust dependency
  patches on Rust 1.88; consume patched documentation sanitization and accepted
  shared workflow action pins.

- Adopt accepted reader preference recovery, inert native search, truthful clipboard feedback, patched publication dependencies and authenticated workflow actions ([#127](https://github.com/bijux/bijux-gnss/pull/127)).

- Allow complete manual documentation admission and independent verification within the shared 60-minute build budget; retain the exact documentation source and protected deployment checks ([#126](https://github.com/bijux/bijux-gnss/pull/126)).

- Keep repository-link warnings within the documentation header while preserving their accessible descriptions ([#125](https://github.com/bijux/bijux-gnss/pull/125)).

- Bind native documentation dates to committed source, permit Bijux-owned workflow badges, and clarify publication verification ([#124](https://github.com/bijux/bijux-gnss/pull/124)).

- Resolve patched HTTP/2 and TLS dependencies for RUSTSEC-2026-0258 and RUSTSEC-2026-0285 ([#119](https://github.com/bijux/bijux-gnss/pull/119)).

- Adopt trusted manual publication admission and accepted shared documentation policy ([#119](https://github.com/bijux/bijux-gnss/pull/119)).

### Added

- Added repository-specific contribution guidance and coordinated private
  vulnerability reporting policy.

### Fixed

- Preserved the canonical MkDocs hub registry order, shortened GNSS site-tab
  labels, and kept the internal badge catalog out of the published site.
- Excluded both root-level and nested `slow__` tests from the fast nextest lane
  used by pull-request CI.

## 0.1.0 - 2026-07-19

### Added

- Established a Rust workspace with durable ownership boundaries for shared
  contracts, signals and DSP, receiver execution, navigation science, dataset
  infrastructure, operator workflows, scientific test support, repository
  policy, and maintainer automation.
- Implemented multi-constellation GNSS processing across GPS, Galileo,
  GLONASS, and BeiDou, including signal definitions, spreading codes,
  acquisition, tracking, observation production, navigation-message handling,
  and constellation-specific timing and orbit behavior.
- Delivered positioning and integrity capabilities spanning broadcast and
  precise products, atmospheric and antenna corrections, weighted and filtered
  solutions, RAIM, RTK ambiguity resolution, PPP state estimation, uncertainty,
  and explicit refusal evidence.
- Added the `bijux gnss` command and `bijux-gnss` Rust facade for inspecting,
  ingesting, acquiring, tracking, running, replaying, diagnosing, exporting,
  and validating GNSS workflows through typed reports and artifacts.
- Made experiments reproducible through registered datasets, raw-IQ sidecars,
  provenance hashing, typed receiver-profile overrides, deterministic sweep
  expansion, stable run identities, manifests, reports, histories, and artifact
  inspection.
- Built scientific validation around checked-in references, independent truth
  models, deterministic synthetic signals and observations, property tests,
  reference comparisons, performance benchmarks, and evidence-strength
  boundaries that prevent unsupported claims.
- Defined curated public APIs, typed units and identities, versioned artifact
  envelopes, diagnostics, support matrices, feature-gated capabilities, and
  dependency-direction guardrails across the workspace.
- Added repository-wide formatting, linting, audit, test, benchmark, Rustdoc,
  strict MkDocs, artifact-hygiene, standards, packaging, and release-readiness
  lanes with generated outputs contained under `artifacts/`.
- Prepared six Apache-2.0 public crates for crates.io and docs.rs, kept three
  support crates repository-only, and added managed publication workflows for
  crate packages, source bundles, checksums, GHCR, and GitHub Releases.
- Renamed the repository and every maintained product-facing reference from
  `bijux-telecom` to `bijux-gnss`, then established the canonical
  `bijux.io/bijux-gnss/` handbook with package-owned navigation and synchronized
  Bijux governance.

### Security

- Updated `time` to 0.3.47 across the workspace and fuzz lockfiles to address
  `RUSTSEC-2026-0009` (`CVE-2026-25727`), which could allow malicious RFC 2822
  input to exhaust the parser stack.

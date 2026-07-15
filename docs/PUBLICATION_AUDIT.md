# PrecIR 2.1.1 publication audit

Audit date: 2026-07-14

This document records the repository, build, release, and catalog state found before publication work began. Publication assets are being prepared on `release/precir-v2.1.1-publication`; no default branch, tag, release, catalog entry, or promotional post was changed by this work.

## Repository state discovered

- `m133113/PrecIR` is a public GPL-3.0 GitHub fork of `furrtek/PrecIR`.
- `jarhed/PrecIR-flipper-zero` is a sibling fork of the same original repository, not the parent of `m133113/PrecIR` in GitHub's fork metadata.
- The Git remotes are `origin` for `m133113/PrecIR` and `upstream` for `jarhed/PrecIR-flipper-zero`.
- GitHub's default branch is `master` at `fd5212ec6d3057984dc8f49a97ca44e53fd49532`. It presents the older PrecIR tools rather than the reconstructed Flipper application.
- The reconstructed application was pushed on `codex/precir-v2.1-reconstruction` at `e584de8c16c28bb36a8e3d4bd1cc6d1f10f99f1a`.
- Relative to the current `m133113/PrecIR` default branch, that reconstruction is seven commits ahead with 42 changed files, 5,426 insertions, and 63 deletions.
- A draft pull request already exists from the reconstruction branch to `jarhed/PrecIR-flipper-zero`: [jarhed/PrecIR-flipper-zero#1](https://github.com/jarhed/PrecIR-flipper-zero/pull/1). It had no comments, reviews, or reported checks at audit time.
- No tags or published releases existed in either repository. No draft release existed in `m133113/PrecIR`; GitHub does not expose another repository's draft releases to non-maintainers.
- No pull request existed in `m133113/PrecIR` for 2.1.1.
- The initial publication worktree was clean, so no unrelated or uncommitted user changes needed to be moved or overwritten.

## Source and binary state

The reconstructed branch contained:

- Root `README.md`, `CHANGELOG.md`, `RECONSTRUCTION.md`, `CONTRIBUTING.md`, and GPL-3.0 `LICENSE`.
- The Flipper application under `precir/`, with `application.fam` version 2.1.1.
- Python reference-vector tests and portable C11 protocol, image, and profile tests.
- A tracked Momentum FAP and checksum under `precir/dist/`.
- A host-test GitHub Actions workflow.

The tracked `precir/dist/precir.fap` is 44,320 bytes with SHA-256:

```text
48ed5ce3b3e64e6e6da06fda37c6cb65b971a0eb2bef08f90dd86aa1f11e884a
```

A clean build using an isolated Momentum mntm-012 SDK reproduced that file byte for byte. uFBT's application checker reported Flipper hardware target 7 and API 87.1. This establishes source-to-artifact correspondence for the tracked Momentum build; it does not establish physical compatibility with every label.

## Verification results

All checks below passed before publication editing:

| Check | Result |
|---|---|
| Python reference-vector tests | 7 passed |
| Portable C11 protocol test with `-Wall -Wextra -Werror` | Passed |
| Portable C11 image test with `-Wall -Wextra -Werror` | Passed |
| Portable C11 profile test with `-Wall -Wextra -Werror` | Passed |
| Momentum mntm-012 uFBT build | Passed; target 7/API 87.1; 44,320 bytes |
| Momentum mntm-012 uFBT lint | Passed |
| Official Flipper 1.4.3 stable uFBT build | Passed; target 7/API 87.1; 44,320 bytes |
| Official Flipper 1.4.3 stable uFBT lint | Passed |
| Official Flipper 1.4.2-rc uFBT build | Passed; target 7/API 87.1; 44,320 bytes |
| Official Flipper 1.4.2-rc uFBT lint | Passed |

Official 1.4.3 is the current stable release. The audited 1.4.2-rc channel is older, so the official stable build is the separate release asset.

## Official Apps Catalog audit

The current requirements were checked against the official [contribution guide](https://github.com/flipperdevices/flipper-application-catalog/blob/main/documentation/Contributing.md), [manifest specification](https://github.com/flipperdevices/flipper-application-catalog/blob/main/documentation/Manifest.md), validator, and bundle workflow.

PrecIR satisfies the key technical prerequisites:

- Public GitHub source and GPL-3.0 licensing.
- An external application with app ID `precir`; no matching catalog entry was found at audit time.
- Clean uFBT build and lint with the latest official stable SDK.
- A valid 10 x 10 monochrome app icon.

Submission is not ready until all of these are resolved:

- Capture and commit at least one authentic, unmodified qFlipper PNG screenshot at 512 x 256 or 1024 x 512.
- Replace the catalog manifest's source placeholder with the final full 40-character commit SHA.
- Keep the authentic screenshot in the pinned source repository and copy the prepared manifest into `applications/Infrared/precir/` in a catalog fork.
- Resolve the written `major.minor` catalog-version rule versus the current validator/live catalog's acceptance of some three-component versions.
- Run the official catalog bundler against that exact pinned commit.
- Complete the catalog PR checklist, including the AI-assistance disclosure.
- Obtain explicit approval before opening the catalog pull request.

See [`../catalog/STATUS.md`](../catalog/STATUS.md) for the prepared submission state.

## Repository-home recommendation

A dedicated repository such as `PrecIR-Flipper-Zero` is the clearest long-term home because the current fork's default branch and generic metadata hide the application. That is the strongest discoverability option, but creating, detaching, renaming, or transferring a repository requires an explicit decision.

The reversible near-term option is to review and eventually merge this publication work in `m133113/PrecIR`, then make the Flipper application visible from its default branch. Submitting the reconstruction upstream remains possible, but acceptance and repository positioning depend on maintainers who have not been contacted.

No structural choice was made during this audit. Detailed tradeoffs and proposed metadata are in [`REPOSITORY_METADATA.md`](REPOSITORY_METADATA.md).

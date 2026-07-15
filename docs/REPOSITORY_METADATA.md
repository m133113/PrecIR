# Repository metadata recommendations

These are proposed GitHub settings and discoverability choices only. No repository setting, name, default branch, topic, social preview, or ownership relationship should be changed without explicit project-owner approval.

## Recommended public identity

**Repository name**

```text
PrecIR-Flipper-Zero
```

This name makes the runnable Flipper application distinguishable from the broader original PrecIR research/tool collection. Renaming the current repository or creating a dedicated repository would affect links and fork relationships, so this recommendation is intentionally not applied here.

**Repository description**

```text
Flipper Zero app for transmitting images to compatible Pricer infrared electronic shelf labels using the built-in IR LEDs.
```

**Suggested homepage after the release is public**

```text
https://github.com/m133113/PrecIR/releases/tag/v2.1.1
```

Until then, use the repository URL rather than a release link that returns an error.

**Recommended topics**

```text
flipper-zero
flipperzero
flipper-app
electronic-shelf-label
esl
e-paper
infrared
pricer
embedded-c
reverse-engineering
momentum-firmware
fap
```

The topic list should describe the implementation without implying endorsement by Flipper Devices, Momentum, or Pricer.

## Positioning statement

Use this as the longer project summary in release copy, pinned discussions, and directory submissions:

> PrecIR is a Flipper Zero application for transmitting images and segment updates to compatible Pricer infrared electronic shelf labels using the built-in IR emitters. Version 2.1.1 reconstructs a source-lost saved-profile Momentum release into reproducible, reviewable GPL-3.0 source, documents recovered behavior and parity differences, fixes correctness issues, and adds verification tests.

Avoid calling PrecIR the first Flipper ESL application or an official Flipper, Momentum, Pricer, or firmware project. Compatibility should always be reported per exact label model and configuration.

## Attribution and provenance block

Keep the following history prominent in the README, release notes, and any future repository transfer or split:

- Original PrecIR protocol research and tools: furrtek.
- Initial Flipper Zero application port: jarhed.
- Reconstruction input: the surviving unstripped PrecIR 2.1 Momentum FAP, earlier GPL sources, documented behavior, and verification tests.
- Version 2.1.1 is a functional source reconstruction with documented fixes and parity differences; it is not presented as the lost original source tree and is not expected to be byte-for-byte identical to the old executable.
- License: GNU General Public License v3.0.

Preserve repository history and license notices if the project is ever renamed, transferred, or moved.

## Repository-home options

The current repository is a fork of the original PrecIR project, while its default branch presents the older general-purpose tool collection. That structure makes the Flipper application harder to discover.

### A. Dedicated `PrecIR-Flipper-Zero` repository

Best long-term discoverability: the name, default branch, Releases page, Apps Catalog source path, and README would all point directly to the Flipper application. Preserve complete GPL attribution and link both the original PrecIR project and jarhed's port. Creating or detaching a repository requires explicit approval and should include a redirect/link plan.

### B. Keep this repository and surface the app on the default branch

Lowest-friction option for retaining the current fork network and URLs. A publication pull request could make the Flipper application visible from the default branch while retaining the original tools in documented subdirectories/history. Merging that pull request or changing the default branch requires explicit approval.

### C. Offer the reconstruction upstream

Potentially useful if an upstream maintainer wants to host or link the maintained Flipper release. Acceptance and preferred structure are unknown, so no contact or submission should occur without approval. Attribution must not be confused with endorsement.

**Recommendation:** Option A provides the clearest independent identity and strongest long-term discoverability. Option B is the most reversible near-term path and preserves the existing repository/fork context. Prepare publication assets in the current repository, then ask the owner to choose before any rename, new repository, merge, or default-branch change.

## Release metadata

**Release title**

```text
PrecIR 2.1.1 for Flipper Zero
```

**Tag**

```text
v2.1.1
```

**Binary naming pattern**

```text
precir-v2.1.1-<firmware>-<firmware-version>-api<api>.fap
```

Only publish a firmware-labelled binary after that exact build passes its target/API check and relevant tests. Keep `SHA256SUMS.txt` beside the release assets.

## Social preview

Prepare a 1280 x 640 preview according to [`SOCIAL_PREVIEW.md`](SOCIAL_PREVIEW.md). Prefer authentic, permission-cleared hardware media. If only promotional art is available, label it clearly and do not present it as proof of operation.

Suggested image text:

```text
PrecIR 2.1.1
Reconstructed GPL source for Pricer ESLs
Stock Flipper • Built-in IR • Saved ESL Profiles
```

## Suggested GitHub labels

These labels would make issue triage easier after publication:

| Label | Purpose |
| --- | --- |
| `compatibility-report` | Model-specific tag test results |
| `confirmed-compatible` | Maintainer-reviewed successful reports |
| `needs-reproduction` | Result or defect awaiting independent confirmation |
| `firmware-compatibility` | SDK/API/build-target issues |
| `image-format` | BMP decoding, scaling, planes, or encoding |
| `infrared-protocol` | PP4/PP16 framing or timing |
| `profiles` | Saved-tag persistence and workflow |
| `documentation` | Documentation-only corrections |
| `responsible-use` | Safety, authorization, or scope concerns |

Do not treat a user-submitted report as confirmed until its model, firmware, PrecIR version, settings, and result are specific enough to reproduce.

## Suggested pinned content

After publication, consider pinning:

1. The `v2.1.1` release.
2. A compatibility-report issue or discussion that links to `TAG_COMPATIBILITY.md`.
3. The reconstruction/provenance explanation.

Do not pin a promotional claim that outruns the verified model list or firmware target.

## Metadata approval checklist

- [ ] The owner has selected repository-home option A, B, or C.
- [ ] Any rename, transfer, new repository, merge, or default-branch change has separate explicit approval.
- [ ] The repository description and topics match the current shipped behavior.
- [ ] The public release URL exists before it is used as the homepage.
- [ ] The social preview uses authentic media or clearly labelled promotional artwork.
- [ ] GPL licensing and full furrtek/jarhed/reconstruction attribution remain visible.
- [ ] No metadata claims official support, first-of-kind status, or universal compatibility.
- [ ] The responsible-use boundary specifies owned or explicitly authorized ESL hardware.

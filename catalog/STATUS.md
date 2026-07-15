# Catalog submission status

This directory is a preparation skeleton. Its manifest must eventually be copied to applications/Infrared/precir/manifest.yml in a fork of the official Flipper Apps Catalog.

## Ready

- The source repository is public and licensed under GPL version 3.
- The application ID is precir and the category is Infrared.
- The selected source directory is precir, where application.fam is located.
- Version 2.1.1 is declared by application.fam.
- The existing icon at images/precir_10px.png was verified as a 10 by 10 PNG containing only pure black pixels, which satisfies the catalog image validator.
- README.md and changelog.md under precir use only catalog-compatible Markdown.
- The unchanged source builds, passes APPCHK for target 7 and API 87.1, and passes uFBT lint with official Flipper 1.4.3 stable.
- The unchanged source also builds and lints with official 1.4.2-rc; that RC is older than stable 1.4.3.

## Blocking work

- Resolve the catalog version-format discrepancy. The written manifest specification says `major.minor`, while the current validator and live catalog contain accepted three-component versions. This skeleton retains `2.1.1` to match the source release; confirm it with the final bundler and reviewer rather than silently changing `application.fam` or mislabeling the release.
- Capture at least one authentic screenshot with qFlipper. Do not resize, crop, recolor, redraw, or otherwise modify it.
- The screenshot must be an original qFlipper PNG at 512 by 256 or 1024 by 512 pixels.
- Save the screenshot below precir/screenshots and replace the obvious screenshot placeholder in manifest.yml with its real path.
- Commit all final source metadata and screenshots to the public source repository.
- Replace the commit placeholder in manifest.yml with that final full 40-character commit SHA.
- Copy manifest.yml to applications/Infrared/precir/manifest.yml in a Flipper Apps Catalog fork.
- Run python tools/bundle.py --nolint applications/Infrared/precir/manifest.yml bundle.zip from a prepared catalog checkout and fix every reported error.
- Submit the catalog pull request only after bundle validation succeeds.

Exact setup and validation commands are in [`VALIDATION.md`](VALIDATION.md).

The current manifest intentionally cannot validate while either placeholder remains. No screenshot has been fabricated.

## Moderation notes

- Describe PrecIR as a tool for compatible electronic shelf labels that the user owns or is authorized to manage.
- Do not use copyrighted character artwork, retail-tampering demonstrations, or third-party logos in catalog screenshots.
- State that PrecIR is an independent project and is not affiliated with or endorsed by Pricer.
- Disclose the reconstruction and Codex assistance in the pull request.

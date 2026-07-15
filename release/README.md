# PrecIR 2.1.1 release package

This directory is an approval-ready release package. It is not evidence that a GitHub release, tag, Apps Catalog entry, or firmware endorsement already exists.

## Assets

| File | Intended firmware | Target/API | Size | Build result |
|---|---|---|---:|---|
| `precir-v2.1.1-momentum-mntm-012-api87.1.fap` | Momentum mntm-012 | 7 / 87.1 | 44,320 bytes | Build, APPCHK, and lint pass |
| `precir-v2.1.1-official-1.4.3-api87.1.fap` | Official Flipper 1.4.3 stable | 7 / 87.1 | 44,320 bytes | Build, APPCHK, and lint pass |

Both files come from the same unchanged PrecIR 2.1.1 source at reconstruction commit `e584de8c16c28bb36a8e3d4bd1cc6d1f10f99f1a`. SDK and build metadata can produce different FAP bytes even when the application source and API are the same, so the builds are named separately and have separate checksums.

The official build used uFBT 0.2.6 with the official stable 1.4.3 F7 SDK. That SDK archive had SHA-256 `2e89e70c6b5770440cbf02f2ca01a2f8804e05ddb77f66afdd23ed2584740c7f` during the 2026-07-14 verification. The same unchanged source also built and linted against official 1.4.2-rc/API 87.1, but no RC asset is packaged because that RC is older than stable 1.4.3.

The Momentum asset is the tracked `precir/dist/precir.fap` copied under a descriptive release filename after a clean mntm-012 rebuild reproduced its 44,320 bytes and SHA-256 exactly.

## Install

Choose the file matching the installed firmware, rename the copy to `precir.fap`, and place it at:

```text
/ext/apps/Infrared/precir.fap
```

Do not rename one firmware build to imply that it was built for another SDK.

## Verify checksums

PowerShell:

```powershell
Get-ChildItem *.fap | Get-FileHash -Algorithm SHA256
Get-Content SHA256SUMS.txt
```

Linux or macOS:

```text
sha256sum -c SHA256SUMS.txt
```

See [`RELEASE_NOTES.md`](RELEASE_NOTES.md) for the proposed GitHub release text and [`BUILD_PROVENANCE.json`](BUILD_PROVENANCE.json) for machine-readable build evidence. Publishing the `v2.1.1` tag and release still requires explicit approval.

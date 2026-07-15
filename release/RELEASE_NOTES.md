# PrecIR 2.1.1 for Flipper Zero

PrecIR transmits images and segment updates to compatible infrared Pricer electronic shelf labels using a stock Flipper Zero's built-in IR LEDs. This release provides reviewable GPL source, saved tag profiles, guided Test Clear calibration, custom BMP support, and separate FAPs for Momentum mntm-012 and official Flipper firmware 1.4.3.

## Reconstruction background

The saved-profile PrecIR release survived as an unstripped Momentum 2.1 FAP after its matching C source tree was lost. Version 2.1.1 reconstructs the recovered formats, screens, settings, repeat counts, and workflows into buildable source, documents deliberate parity differences, and adds portable verification. It is not claimed to be a byte-for-byte recreation of the lost source tree.

The work preserves furrtek's original PrecIR protocol research and tools, jarhed's initial Flipper Zero port, the surviving 2.1 binary's provenance, and GPL-3.0 licensing.

## Major features

- Stock Flipper Zero transmission at approximately 1.25 MHz; no ESP32 is required.
- PP4 and PP16 graphical transmission.
- Up to eight saved profiles containing barcode, BMP path, size, plane mode, protocol, and page.
- Sixteen-setting Test Clear flow with a five-second observation period and saved result.
- 208 x 112 and 296 x 128 targets.
- One-plane black/white and two-plane black/white/red output.
- Bounded uncompressed 24-bit and 32-bit BMP decoding, center-crop/scale, raw data, and PrecIR RLE.
- Send Saved Image, Clear With Saved, settings editing, and raw segment updates.
- Exact active-configuration and frame-progress display with cancellation between complete frames.

## Reliability and correctness

- Wake frames repeat 400 times, parameter frames 15 times, image data frames 4 times, refresh frames 20 times, and segment frames 101 times.
- Corrected Delete Tag's button branch and Clear With Saved's transmission kind.
- Preserved the selected BMP path through decoding and saves it only after success.
- Corrected profile-entry state handling and calibration allocation failure behavior.
- Restored the reference black/white/red accent code.
- Added strict BMP bounds and overflow checks plus transactional profile persistence.
- Added Python reference vectors, three C11 host suites, and non-transmitting runtime self-tests.

## Installation

Download the FAP matching the installed firmware:

- `precir-v2.1.1-momentum-mntm-012-api87.1.fap`
- `precir-v2.1.1-official-1.4.3-api87.1.fap`

Copy it to the Flipper SD card as:

```text
/ext/apps/Infrared/precir.fap
```

Then open **Apps > Infrared > PrecIR**. Remove duplicate older builds if more than one PrecIR entry appears.

## Verified firmware and API

| SDK | Target | API | Build | Lint | FAP size |
|---|---:|---:|---|---|---:|
| Momentum mntm-012 | 7 | 87.1 | Pass | Pass | 44,320 bytes |
| Official Flipper 1.4.3 stable | 7 | 87.1 | Pass | Pass | 44,320 bytes |
| Official Flipper 1.4.2-rc | 7 | 87.1 | Pass | Pass | 44,320 bytes |

The RC result is an audit only; no RC asset is included because 1.4.2-rc is older than stable 1.4.3. These are source-build and API-check results, not official support or runtime validation on every firmware configuration.

## Known hardware result

During development of the saved-profile release, one Pricer SmartTAG HD Large Red was reported to clear with 296 x 128, two planes, PP4, page 0, Test Clear selection 1. This is a model-specific report, not a family-wide compatibility claim, and the reconstructed 2.1.1 build still needs independent physical revalidation. Battery condition, alignment, ambient light, hardware revision, and tag firmware can affect results.

## Limitations

- PrecIR is transmit-only on stock Flipper hardware and cannot receive a 1.25 MHz acknowledgement.
- It supports compatible optical Pricer protocols, not unrelated RF or BLE ESLs.
- Four-color output is experimental and not broadly verified.
- Segment mappings vary by model.
- The Android barcode-scanner companion and BLE RPC receiver are not included.
- An emitted transfer does not prove the tag received or applied it.

## Responsible use

Use PrecIR only with electronic shelf labels you own or are explicitly authorized to operate. It is intended for surplus-hardware reuse, e-paper art, protocol research, software preservation, and authorized testing. Do not use it on deployed retail infrastructure without permission. Updating a display does not change a retailer's product or price database.

PrecIR is not affiliated with or endorsed by Flipper Devices, Momentum, or Pricer.

## Credits and license

- Original PrecIR protocol research and tools: furrtek
- Initial Flipper Zero application port: jarhed
- Saved-profile reconstruction, fixes, tests, and publication work: PrecIR contributors

Released under GPL-3.0. See `LICENSE`, `RECONSTRUCTION.md`, and `CHANGELOG.md` in the source repository.

## SHA-256

```text
48ed5ce3b3e64e6e6da06fda37c6cb65b971a0eb2bef08f90dd86aa1f11e884a  precir-v2.1.1-momentum-mntm-012-api87.1.fap
bd6ca6800caf9b7d1fae0c3ff9bfe7f8b8bda6887db289c84c7bb572eb8152f9  precir-v2.1.1-official-1.4.3-api87.1.fap
```

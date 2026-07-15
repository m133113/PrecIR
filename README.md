# PrecIR 2.1.1 for Flipper Zero

PrecIR is a Flipper Zero application for transmitting images to compatible Pricer infrared electronic shelf labels (ESLs) using the Flipper's built-in IR LEDs. It supports saved tag profiles, guided calibration, custom BMP images, and black/white/red output without an ESP32 or external transmitter.

> **Authentic demo media is still needed.** This project deliberately does not use a generated hardware photo or simulated app screenshot as proof. See the [media checklist](docs/media/README.md) for the exact qFlipper screenshot and owned-hardware demonstration needed before public launch.

## Install

1. Choose the FAP built for your firmware:
   - Momentum `mntm-012`: [`release/precir-v2.1.1-momentum-mntm-012-api87.1.fap`](release/precir-v2.1.1-momentum-mntm-012-api87.1.fap)
   - Official Flipper firmware `1.4.3`: [`release/precir-v2.1.1-official-1.4.3-api87.1.fap`](release/precir-v2.1.1-official-1.4.3-api87.1.fap)
2. Copy the selected file to the SD card as:

   ```text
   /ext/apps/Infrared/precir.fap
   ```

3. On the Flipper, open **Apps > Infrared > PrecIR**.

Remove older duplicate PrecIR FAPs if the app appears more than once. A FAP built for a different firmware API may be rejected or fail to load; use the build matching your firmware rather than renaming one build to look compatible.

## Highlights

- Uses a stock Flipper Zero and its built-in IR LEDs at approximately 1.25 MHz.
- Saves up to eight tag profiles: barcode, BMP path, display size, plane mode, PP4/PP16 protocol, and page.
- Guides the user through 16 **Test Clear** combinations and saves the observed working configuration.
- Sends 208 x 112 or 296 x 128 images in one-plane black/white or two-plane black/white/red mode.
- Accepts bounded, uncompressed 24-bit and 32-bit BMP pixel data, then selects raw or PrecIR RLE encoding.
- Sends saved images, an all-white frame with saved settings, or 23-byte segment patterns.
- Includes portable protocol, image, and profile tests plus runtime self-tests.

## Verified firmware compatibility

These are build and API-check results, not claims of endorsement by a firmware project or proof that every ESL works.

| Firmware SDK | API | Target | Build | Lint | Release asset |
|---|---:|---:|---|---|---|
| Momentum `mntm-012` | 87.1 | 7 | Pass, 44,320 bytes | Pass | Included |
| Official Flipper `1.4.3` stable | 87.1 | 7 | Pass, 44,320 bytes | Pass | Included |
| Official Flipper `1.4.2-rc` | 87.1 | 7 | Pass, 44,320 bytes | Pass | Audit only; older than stable |

The planned [PrecIR 2.1.1 release page](https://github.com/m133113/PrecIR/releases/tag/v2.1.1) will become valid only after the release is approved and published. Checksums and draft release notes are already available in [`release/`](release/README.md).

> **Responsible use:** Test only electronic shelf labels you own or are explicitly authorized to operate. PrecIR is intended for surplus-hardware reuse, e-paper art, protocol research, preservation, and authorized testing. Updating a display does not update a retailer's price database. The project is not affiliated with or endorsed by Flipper Devices, Momentum, or Pricer.

## What PrecIR does

PrecIR addresses compatible optical Pricer labels from their complete 17-character printed barcode, prepares display or segment data, and transmits PP4 or PP16 frames through the Flipper's IR hardware. For graphical tags it can center-crop and scale a BMP, generate the configured color planes, choose raw or RLE data, transmit the update, and request a refresh.

The stock Flipper is sufficient. An external high-speed IR module may improve optical range, but it is optional; a module designed only for 38 kHz remote-control signals may not work at 1.25 MHz.

## What PrecIR does not do

- It does not discover labels or read their barcode over IR.
- It does not receive an acknowledgement from the label. The stock IR receiver is designed around 38 kHz, not the 1.25 MHz PrecIR carrier.
- It does not support unrelated RF or BLE ESL systems.
- It does not change a point-of-sale database or product price.
- It does not prove compatibility merely because a size, color, or protocol option is present.
- It does not include the proposed Android barcode-scanner companion or BLE RPC receiver.

## Saved-profile workflow

1. Select **+ New Tag** and enter the complete 17-character Pricer barcode.
2. If the model settings are unknown, choose **Test Clear**.
3. Keep the Flipper aimed at the tag while it sends a white frame, then observe the tag during the five-second wait.
4. Press **Save** only when the label clears correctly; otherwise choose **Next**.
5. Choose a BMP under `/ext`, then use **Send Saved Image**.

Each profile stores its barcode, BMP path, display size, plane mode, protocol, and page in the checksummed `PCRP` v1 file `/data/precir/profiles.dat`. BMP paths are committed only after a successful decode.

Saved-tag actions include:

- **Choose/Change BMP** — validate and store a new image path.
- **Send Saved Image** — decode and send that image with the saved configuration.
- **Clear With Saved** — send one white image with the saved configuration.
- **Test Clear** — run the guided 16-setting calibration again.
- **Edit Settings** — change size, planes, protocol, or page directly.
- **Set Segments** — send a 23-byte segment bitmap entered as 46 hexadecimal characters.
- **Delete Tag** — remove the profile without deleting the BMP from the SD card.

E-paper refresh can continue after the Flipper finishes emitting. Keep both devices still for several more seconds. **Transfer sent** means every frame was emitted; it is not confirmation from the tag.

## Test Clear and the reported selection

Test Clear tries combinations of:

- 296 x 128 and 208 x 112
- one or two image planes
- PP4 and PP16
- page 0 and page 1

Selection 1 is `296x128`, two planes, PP4, page 0. That selection was reported working on one SmartTAG HD Large Red during development of the saved-profile release. It is a model-specific observation, not a universal default, and the reconstructed 2.1.1 build still benefits from independent physical revalidation.

## Known compatibility

Only evidence actually reported to this project is listed here. Unit age, batteries, ambient light, alignment, and label firmware can change results even within one model.

| Manufacturer | Model | Display | Planes | Protocol | Page | Calibration | Evidence |
|---|---|---:|---:|---|---:|---:|---|
| Pricer | SmartTAG HD Large Red | 296 x 128 | 2 | PP4 | 0 | 1 | Test Clear result reported during saved-profile development; model-specific and awaiting independent 2.1.1 revalidation |

See [`TAG_COMPATIBILITY.md`](TAG_COMPATIBILITY.md) for evidence rules and the full record. Test an owned or authorized label, then [submit a compatibility report](https://github.com/m133113/PrecIR/issues/new?template=tag-compatibility.yml) without exposing a unique full barcode.

## Image requirements

- Windows BMP signature and a DIB header of at least 40 bytes
- One image plane in the BMP header
- Uncompressed `BI_RGB` pixel data
- 24-bit BGR or 32-bit BGRA pixels
- Positive width and either top-down or bottom-up row order
- A file stored somewhere under `/ext`

The app center-crops and scales input to the selected display. Exact 208 x 112 or 296 x 128 assets give the most predictable composition. Use strong black, white, and red regions for accent-color tags. Four-color encoding exists for protocol experimentation but has not been broadly verified on physical models.

## Troubleshooting

| Symptom | Checks |
|---|---|
| App will not load | Confirm the FAP matches the installed firmware and API. Remove duplicate older FAPs. |
| Tag never reacts | Confirm it is an optical Pricer model, check batteries, dim strong ambient light, and aim the Flipper's top IR edge directly at the receiver from close range. |
| Test Clear works but an image does not | Re-save the selected profile, verify the image format, retry **Clear With Saved**, and keep aiming through every data frame and the later refresh. |
| BMP decode fails | Use an uncompressed 24-bit or 32-bit BMP under `/ext`; ensure it was not moved after being saved. |
| Partial or garbled image | Recheck display size, planes, protocol, and page; retry at closer range without movement. |
| No immediate visible refresh | Wait up to several more seconds after transmission. E-paper refresh is separate from the IR transfer. |
| Segment output is wrong | Segment mappings differ by model; the app accepts raw 23-byte patterns and is not a model-aware price editor. |

## Build

Install [uFBT](https://pypi.org/project/ufbt/) and keep separate `UFBT_HOME` directories for different firmware SDKs.

For the current official stable SDK:

```powershell
python -m pip install --upgrade ufbt
$env:UFBT_HOME = "$HOME\.ufbt-official-release"
ufbt update --channel release --hw-target f7
Set-Location precir
ufbt
ufbt lint
```

For Momentum, install/select the `mntm-012` SDK in an isolated `UFBT_HOME`, then run `ufbt` and `ufbt lint` from `precir/`. The build writes `precir/dist/precir.fap`; uFBT's application checker must report hardware target 7 and API 87.1 for the advertised builds.

## Verify

Run the Python reference vectors:

```powershell
python -m unittest discover -s tests -v
```

The C11 host suite compiles the real portable protocol, image, and profile implementations with `-Wall -Wextra -Werror`. Exact commands are in [`tests/README.md`](tests/README.md). Publication metadata, relative links, catalog files, and release checksums can be checked with:

```powershell
python tools_python/verify_publication.py
```

The FAP also performs protocol, image-codec, and waveform self-tests during startup without energizing the IR transmitter. These checks do not replace oscilloscope measurements or physical testing on each tag model.

## Source layout

- `precir/precir_profiles.*` — stable profile format, validation, CRC-32, and transactional saves
- `precir/precir_protocol.*` — barcode/PLID validation, CRC-16, and protocol frames
- `precir/precir_image.*` — bounded BMP reading, scaling, color planes, RLE, and white payloads
- `precir/precir_ir.*` — direct TIM1 carrier generation, PP4/PP16 timing, repeats, and cancellation
- `precir/precir_scene_*.c` — menus, profile workflow, calibration, and progress UI
- `tests/` — portable golden-vector and storage-format tests
- `release/` — approval-ready binaries, checksums, and release notes
- `catalog/`, `precir/README.md`, and `precir/changelog.md` — unsubmitted official Apps Catalog preparation

## Limitations

- Physical compatibility is presently documented for only one reported tag model/configuration.
- Optical range depends on alignment, ambient light, tag battery condition, receiver sensitivity, and firmware.
- The stock Flipper cannot demodulate this 1.25 MHz optical traffic for acknowledgement or sniffing.
- Segment bit mappings vary by model.
- Four-color output is experimental and has no broad compatibility claim.
- Bluetooth phone scanning is not part of version 2.1.1.

## Reconstruction and provenance

The saved-profile PrecIR release survived as an unstripped Momentum 2.1 FAP after its matching C source tree was lost. Version 2.1.1 reconstructs that behavior into reviewable, buildable GPL source, preserves recovered data formats and workflows, fixes identified correctness problems, and adds verification tests. It is functionally equivalent by design but is not claimed to be byte-for-byte source reproduction of the lost tree.

Read [`RECONSTRUCTION.md`](RECONSTRUCTION.md) for the surviving binary's checksum, exactly recovered behavior, intentional fixes, and documented parity differences. See [`CHANGELOG.md`](CHANGELOG.md) for the complete 2.1.1 change record. This reconstruction was AI-assisted under human direction; protocol claims were checked against the surviving executable, original tools, source, or tests where possible.

## Credits and license

- Original PrecIR protocol research and tools: [furrtek](https://github.com/furrtek/PrecIR)
- Initial Flipper Zero application port: [jarhed](https://github.com/jarhed/PrecIR-flipper-zero)
- Saved-profile source reconstruction, fixes, tests, and publication work: PrecIR contributors

PrecIR is distributed under the [GNU General Public License v3.0](LICENSE). Contributions must preserve attribution and clearly distinguish verified behavior from inference; see [`CONTRIBUTING.md`](CONTRIBUTING.md).

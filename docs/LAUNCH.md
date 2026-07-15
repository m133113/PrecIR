# PrecIR 2.1.1 launch kit

These drafts are publication material, not a record of posts already made. Replace every bracketed placeholder, verify every link, and obtain project-owner approval before sending, posting, opening a pull request, or contacting a maintainer. Do not announce the release until the `v2.1.1` release and its checksum are actually public.

Every venue should keep the same responsible-use boundary: PrecIR is for electronic shelf labels (ESLs) that the operator owns or is explicitly authorized to test. Do not frame the project around changing prices, interacting with deployed retail equipment, or bypassing access controls. Updating an ESL display does not update a retailer's price database.

## Shared facts to verify before launch

- Repository: <https://github.com/m133113/PrecIR>
- Proposed release: `PrecIR 2.1.1 for Flipper Zero`
- Proposed tag: `v2.1.1`
- Release URL after publication: <https://github.com/m133113/PrecIR/releases/tag/v2.1.1>
- Install path: `/ext/apps/Infrared/precir.fap`
- Verified builds: Flipper Zero hardware target 7/API `87.1` on Momentum `mntm-012` and official Flipper firmware `1.4.3` stable
- Reported model-specific hardware result: SmartTAG HD Large Red, 296 x 128, two planes, PP4, page 0, Test Clear selection 1; reconstructed 2.1.1 still needs independent physical revalidation
- License: GNU GPL v3.0
- Credits: furrtek's original PrecIR protocol research and tools; jarhed's initial Flipper Zero port; the contributors who reconstructed and verified the saved-profile release
- Media: use only authentic project photos, video, and qFlipper screenshots. Do not imply a graphic mockup is evidence of hardware operation.

Before posting, replace at least `[RELEASE URL]`, `[FAP URL]`, `[CHECKSUM]`, `[PUBLICATION PR URL]`, `[COMPATIBILITY REPORT URL]`, and `[AUTHENTIC MEDIA URL]` where they appear. Delete unused placeholders rather than publishing them.

## 1. GitHub release announcement

**Suggested title**

> PrecIR 2.1.1 for Flipper Zero: the lost-source saved-profile release has been reconstructed

**Draft body**

> PrecIR 2.1.1 turns a previously distributed, source-lost Momentum FAP into reproducible and reviewable GPL-3.0 source.
>
> PrecIR transmits images and segment updates to compatible Pricer infrared ESLs using a stock Flipper Zero's built-in IR emitters. No ESP32 or external transmitter is required for the verified setup. This release includes up to eight saved tag profiles, a guided 16-setting Test Clear calibration flow, 24/32-bit uncompressed BMP input, PP4 and PP16 transmission, black/white/red output, strengthened frame repeats, and portable verification tests.
>
> The reconstruction started from furrtek's PrecIR protocol research and tools, jarhed's initial Flipper Zero port, and the surviving unstripped 2.1 Momentum FAP. Version 2.1.1 documents recovered behavior, intentional parity differences, and correctness fixes instead of presenting reconstructed source as the lost original tree.
>
> Separate FAPs passed build, APPCHK, and lint for Momentum `mntm-012` and official Flipper `1.4.3`, both at API `87.1` / hardware target 7. The model-specific hardware result currently recorded is SmartTAG HD Large Red at 296 x 128, two planes, PP4, page 0, Test Clear selection 1. Compatibility with other tags or firmware configurations is not implied.
>
> Install: download `[FAP URL]`, verify SHA-256 `[CHECKSUM]`, and copy it to `/ext/apps/Infrared/precir.fap`.
>
> Release notes and source: `[RELEASE URL]`
> Reconstruction notes: [RECONSTRUCTION.md](https://github.com/m133113/PrecIR/blob/[PUBLICATION COMMIT]/RECONSTRUCTION.md)
> Report an owned or authorized tag: `[COMPATIBILITY REPORT URL]`
>
> Use PrecIR only with ESL hardware you own or are explicitly authorized to operate.

## 2. Momentum Discord

**Suggested message**

> **PrecIR 2.1.1: the lost-source Flipper Zero Pricer ESL app has been reconstructed**
>
> A saved-profile PrecIR build survived as an unstripped Momentum FAP after its matching source tree was lost. The 2.1.1 project reconstructs that release as reviewable GPL source, documents what was recovered versus intentionally fixed, and adds portable tests.
>
> Highlights: stock Flipper built-in IR, saved profiles for up to eight tags, guided Test Clear calibration, PP4/PP16, 208 x 112 and 296 x 128 BMP workflows, and black/white/red encoding. The prebuilt FAP is verified specifically for Momentum `mntm-012` / API `87.1`; this is not a claim of official Momentum support.
>
> Source and release: `[RELEASE URL]`
> Demo from owned hardware: `[AUTHENTIC MEDIA URL]`
>
> If you own a compatible Pricer tag, model-specific reports are welcome: `[COMPATIBILITY REPORT URL]`. Please test only equipment you own or have explicit permission to operate.

## 3. Official Flipper Discord

**Suggested message**

> **PrecIR 2.1.1 source-reconstruction project**
>
> PrecIR is a GPL-3.0 Flipper app that transmits images to compatible Pricer optical ESLs with the Flipper's built-in IR LEDs. The saved-profile release had survived only as an unstripped FAP, so 2.1.1 reconstructs its source, records provenance and parity differences, fixes several correctness issues, and adds host-side verification.
>
> Separate prebuilt binaries passed build, APPCHK, and lint for Flipper hardware target 7/API `87.1` on Momentum `mntm-012` and official Flipper firmware `1.4.3`. This is independent compatibility verification, not official Flipper or firmware-project support.
>
> Project: `[RELEASE URL]`
> Technical reconstruction notes: `[RECONSTRUCTION URL]`
> Authentic demo: `[AUTHENTIC MEDIA URL]`
>
> The project is looking for compatibility reports from people testing their own or explicitly authorized Pricer ESLs: `[COMPATIBILITY REPORT URL]`.

## 4. r/flipperzero

**Suggested title**

> PrecIR 2.1.1: reconstructed GPL source for a saved-profile Pricer ESL app

**Draft post**

> A completed PrecIR 2.1 Momentum FAP survived after its matching source tree was lost. PrecIR 2.1.1 reconstructs that release into buildable, reviewable GPL source and documents exactly which behavior was recovered, which differences are deliberate, and which bugs were fixed.
>
> The app uses the stock Flipper Zero's built-in IR emitters to send images or segment updates to compatible Pricer infrared ESLs. It includes eight saved profiles, a guided 16-setting Test Clear calibration workflow, PP4/PP16, 24/32-bit uncompressed BMP loading, and black/white/red output. No ESP32 is needed for the verified setup.
>
> Separate FAPs are verified for Momentum `mntm-012` and official Flipper `1.4.3`, both on API `87.1`. So far, the only model-specific result documented is a SmartTAG HD Large Red using 296 x 128, two planes, PP4, page 0, selection 1. Other models should be treated as unverified until reported.
>
> Source/release: `[RELEASE URL]`
> Authentic hardware demo: `[AUTHENTIC MEDIA URL]`
> Compatibility report form: `[COMPATIBILITY REPORT URL]`
>
> Credits go to furrtek for the original protocol research and tools, jarhed for the initial Flipper port, and the reconstruction contributors. Please use it only with owned, surplus, or explicitly authorized hardware.

## 5. Existing Flipper Forum Pricer ESL thread

**Reply rather than opening a duplicate thread. Confirm the existing thread is still the appropriate venue.**

**Suggested reply**

> An update for anyone following the Pricer ESL work: PrecIR 2.1.1 has reconstructed the saved-profile Flipper release from the surviving unstripped Momentum FAP and earlier GPL sources.
>
> The repository now documents provenance, recovered file formats and behavior, intentional parity differences, and correctness fixes. It also includes portable protocol/image/profile tests, separately verified Momentum `mntm-012` and official Flipper `1.4.3` FAPs at API `87.1`, saved tag profiles, guided Test Clear calibration, and 24/32-bit BMP support.
>
> Release/source: `[RELEASE URL]`
> Reconstruction details: `[RECONSTRUCTION URL]`
> Authentic demo: `[AUTHENTIC MEDIA URL]`
>
> Compatibility data is still intentionally narrow. If you own or are authorized to test a Pricer label, please add a model-specific report here: `[COMPATIBILITY REPORT URL]`. Do not test labels deployed by a retailer or another owner.

## 6. Awesome Flipper Zero pull request

**Suggested PR title**

> Add PrecIR Flipper Zero ESL application

**Suggested list entry**

> - [PrecIR](https://github.com/m133113/PrecIR) - Transmits images and segment updates to compatible Pricer infrared ESLs using the built-in IR LEDs; includes saved profiles and guided calibration.

**Draft PR body**

> Adds PrecIR, a GPL-3.0 external Flipper application for owned or authorized Pricer infrared ESL hardware.
>
> Why it may be useful to this list:
>
> - Source and reconstruction provenance are public.
> - Separate prebuilt FAPs are available for the verified Momentum mntm-012 and official Flipper 1.4.3 targets.
> - Portable protocol, image, and profile tests are included.
> - Stock Flipper IR hardware is sufficient for the verified setup.
>
> Project release: `[RELEASE URL]`
> Publication PR: `[PUBLICATION PR URL]`
> License: GPL-3.0
>
> This entry does not claim official Flipper, Momentum, or Pricer support. Testing is limited to hardware the user owns or is authorized to operate.

## 7. furrtek/PrecIR link request

**Do not send without explicit project-owner approval. This is a request for attribution/linking, not a request to transfer ownership or imply endorsement.**

**Suggested subject/title**

> Optional link to the reconstructed PrecIR 2.1.1 Flipper app

**Draft message**

> Hi furrtek,
>
> I prepared a publication-ready reconstruction of the saved-profile PrecIR Flipper release: `[RELEASE URL]`.
>
> The project explicitly credits your original PrecIR protocol research and tools. It also credits jarhed's initial Flipper port and explains that the 2.1 source was reconstructed from earlier GPL sources, the surviving unstripped Momentum FAP, and verified behavior. It does not present the reconstruction as the lost original tree or imply your endorsement.
>
> If you consider it appropriate, would you be willing to link to the Flipper project from the original PrecIR repository or documentation? A concise possible link is:
>
> `PrecIR for Flipper Zero - reconstructed saved-profile app with GPL source and verification tests`
>
> No action is expected if you would rather keep the original project unchanged. Thank you for publishing the research that made this work possible.

## 8. jarhed/PrecIR-flipper-zero link request

**Do not send without explicit project-owner approval. Avoid implying that reconstructed changes are jarhed's work or that the newer project is official.**

**Suggested subject/title**

> Optional link to the PrecIR 2.1.1 saved-profile reconstruction

**Draft message**

> Hi jarhed,
>
> The saved-profile PrecIR FAP later survived without its matching source tree. I have prepared a GPL-3.0 reconstruction here: `[RELEASE URL]`.
>
> The documentation credits your initial Flipper Zero port and separates recovered behavior, deliberate parity differences, and new correctness fixes. The project preserves your port's place in the history without presenting the reconstructed 2.1.1 work as your release or implying endorsement.
>
> If you think it would help users find the maintained source, would you consider adding an optional link from `jarhed/PrecIR-flipper-zero`? Suggested wording:
>
> `See PrecIR 2.1.1 for the reconstructed saved-profile release, reproducible source, and host verification tests.`
>
> Thank you for creating the original Flipper port. No action is expected if you prefer not to modify the repository.

## 9. Hackaday tip

**Suggested headline**

> Lost-source Flipper Zero ESL app reconstructed from a surviving FAP

**Draft tip**

> PrecIR 2.1.1 is a software-preservation and reverse-engineering story: a useful saved-profile Flipper Zero release survived only as an unstripped Momentum FAP after its matching source tree was lost. Contributors reconstructed it into reproducible GPL-3.0 source using furrtek's original protocol research, jarhed's initial port, executable evidence, and portable verification tests.
>
> The application drives a stock Flipper Zero's built-in IR LEDs at approximately 1.25 MHz to update compatible, owned Pricer ESLs. It supports saved profiles, guided 16-setting calibration, custom BMP images, PP4/PP16, and black/white/red output. Separate builds pass APPCHK and lint for Momentum mntm-012 and official Flipper 1.4.3 at API 87.1. The reconstructed release documents recovered formats and behaviors as well as intentional fixes; it does not claim byte-identical source recovery.
>
> Project and release: `[RELEASE URL]`
> Reconstruction notes: `[RECONSTRUCTION URL]`
> Authentic photos/video: `[AUTHENTIC MEDIA URL]`
> Verification summary: `[TEST RESULTS URL]`
>
> The current binary target is Momentum `mntm-012` / API `87.1`, and compatibility evidence is deliberately model-specific. The maintainers are asking owners of surplus or personal Pricer labels to contribute authorized compatibility reports.

## 10. Show HN

**Use only after the public release, source-build instructions, checksum, authentic media, and issue links are live.**

**Suggested title**

> Show HN: We reconstructed a lost-source Flipper Zero ESL app from its FAP

**Draft post**

> PrecIR 2.1.1 is a GPL source-reconstruction project for a Flipper Zero application that updates compatible Pricer infrared electronic shelf labels.
>
> The saved-profile 2.1 release survived as an unstripped Momentum FAP, but its matching source tree did not. We used earlier GPL sources, protocol research, executable evidence, and golden-vector/portable host tests to reconstruct the application. The repository distinguishes exact recovered behavior from intentional fixes and parity differences; it does not claim that decompilation recreated the original source byte for byte.
>
> Technically, the app generates the documented PP4/PP16 frames and drives the stock Flipper IR hardware at approximately 1.25 MHz. It includes eight persisted tag profiles, bounded BMP decoding, black/white/red encoding, a guided 16-setting calibration flow, and startup self-tests. Separate release artifacts are verified for Momentum `mntm-012` and official Flipper `1.4.3`, both at API `87.1`.
>
> Source/release: `[RELEASE URL]`
> Reconstruction notes: `[RECONSTRUCTION URL]`
> Reproducible verification: `[TEST RESULTS URL]`
> Authentic demo: `[AUTHENTIC MEDIA URL]`
>
> We would especially value review of the reconstruction methodology and compatibility reports from people testing Pricer labels they own or are explicitly authorized to operate: `[COMPATIBILITY REPORT URL]`.

## Final launch sequence

1. Merge the publication work only after explicit approval.
2. Publish `v2.1.1` only after explicit approval and verify that the FAP checksum, release notes, and source tag agree.
3. Replace every placeholder above with a public, durable URL.
4. Add authentic media or explicitly say that none is available.
5. Post first-party announcements before asking third parties to link the project.
6. Ask for compatibility reports, not broad claims of support.
7. Record each approved post URL so later corrections can be made consistently.

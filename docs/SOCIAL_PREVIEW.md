# Social preview and authentic-media specification

No social-preview asset is included yet because no authentic project photograph or hardware-demo frame has been verified for publication. This document is a production specification, not evidence that a preview or demonstration already exists.

## Required output

- Canvas: exactly 1280 x 640 pixels (2:1)
- Color space: sRGB
- Export: PNG for the repository social preview; keep a lossless layered source outside the release asset set
- Safe area: keep essential text and hardware at least 64 pixels from every edge
- Legibility check: readable when reduced to approximately 640 x 320 pixels
- Accessibility: strong light/dark contrast, no text placed over visually busy detail, and meaningful alt text wherever the platform permits it

## Preferred authentic composition

Use a real, permission-cleared photograph showing:

1. A real Flipper Zero running the PrecIR application.
2. A real Pricer ESL owned by the tester or used with explicit authorization.
3. The actual image produced on that ESL during an observed PrecIR test.
4. Enough of the physical setup to make clear that the photograph is a hardware demonstration rather than a rendered mockup.

Recommended layout:

- Left 55%: authentic Flipper-and-ESL photograph, cropped without hiding the optical relationship.
- Right 45%: solid or lightly textured high-contrast panel.
- Primary line: `PrecIR 2.1.1`
- Supporting line: `Reconstructed GPL source for Pricer ESLs`
- Feature line: `Stock Flipper • Built-in IR • Saved ESL Profiles`
- Optional small footer: `Owned or authorized hardware only`

Do not add a Pricer, Flipper Devices, or Momentum logo in a way that implies sponsorship or official support. Product names may be used descriptively in plain text.

## Authentic-media checklist

Before using any photograph, video frame, or screenshot:

- [ ] The ESL and Flipper are owned by the contributor or were tested with the owner's explicit permission.
- [ ] The depicted update was actually sent by PrecIR; it was not composited onto the display afterward.
- [ ] The PrecIR version, firmware name/version, tag model, and working settings were recorded with the test.
- [ ] The tag result is not generalized beyond the exact model and configuration tested.
- [ ] No retail location, live shelf, pricing workflow, barcode belonging to a third party, person, address, serial number, Bluetooth identifier, or other private information is visible.
- [ ] The contributor has granted permission to publish the media under terms suitable for repository and release promotion.
- [ ] Image metadata has been reviewed and sensitive EXIF/GPS data removed from the public copy.
- [ ] The crop does not conceal a cable, add-on, or external transmitter that materially changes the demonstrated setup.
- [ ] The image has not been altered in a way that changes the displayed result or implies functionality that was not observed.
- [ ] Alt text identifies the real hardware and result without claiming official support.

Suggested evidence note to keep with the source media:

```text
Media ID:
Contributor/permission record:
Capture date:
Flipper firmware/version:
PrecIR version:
Tag manufacturer/model:
Resolution/planes:
Protocol/page/calibration selection:
Observed result:
Permitted publication locations:
```

## Application screenshots

For the Flipper Apps Catalog, capture screenshots with qFlipper in the original format and resolution required by the catalog. Keep those files unmodified. A catalog screenshot may be placed into the social-preview composition only as a clearly framed UI inset; retain the untouched original separately for catalog submission.

Useful authentic screens to capture:

- Saved-tag profile list with private barcodes obscured before capture through safe test data, not post-capture manipulation.
- Test Clear candidate screen showing the active configuration.
- Transmission progress screen with no personal paths or identifiers.
- Completion screen with accurate post-refresh guidance.

Do not fabricate UI screenshots from source code or redraw them as though captured from a running Flipper.

## Clearly promotional fallback

If no authentic hardware photograph is available, use a deliberately non-photographic graphic composition:

- Flat line-art silhouette of a Flipper-like handheld and a generic e-paper label.
- Visible label such as `Promotional artwork — not a hardware test photo` in the image description and media caption.
- The same title and feature line specified above.
- No photorealistic generated hardware, simulated on-device screenshot, fake refreshed ESL, or copied third-party product photography.

This fallback can communicate project identity, but it must not be cited as verification or replace authentic catalog screenshots.

## Review before upload

- [ ] Dimensions are 1280 x 640 exactly.
- [ ] `PrecIR 2.1.1` is the most prominent text.
- [ ] The phrase `Stock Flipper • Built-in IR • Saved ESL Profiles` is accurate and legible.
- [ ] Reconstruction/provenance language is visible in either the image or its surrounding description.
- [ ] The preview does not claim first, official, universal, or store-deployment support.
- [ ] Any hardware result shown has a matching compatibility report.
- [ ] Credits remain present in the repository and release copy: furrtek's protocol research/tools, jarhed's initial port, and the saved-profile reconstruction contributors.
- [ ] The final upload has explicit project-owner approval.

# Application Submission

PrecIR 2.1.1 is an infrared communicator for compatible Pricer electronic shelf labels. It supports saved tag profiles, graphical image transmission, white-screen calibration, saved-setting clears, and segmented-display data. The app is intended only for labels the user owns or is authorized to manage.

This submission publishes the reproducible source reconstruction of the previously distributed 2.1 feature set, together with reliability and safety fixes in version 2.1.1.

# Extra Requirements

- No ESP32 or external transmitter is required. PrecIR uses the stock Flipper Zero infrared LEDs.
- A microSD card is required for BMP images and saved profiles.
- A compatible infrared Pricer label with working batteries is required.
- The app is transmit-only on stock hardware because the Flipper infrared receiver cannot demodulate the 1.25 MHz signal.

# Author Checklist (Fill this out)

- [ ] I've read the contribution guidelines and my PR follows them.
- [ ] I own the code I'm submitting or have the code owner's permission to submit it.
- [ ] I have performed a self-review of my own code.
- [ ] I have commented my code, particularly in hard-to-understand areas.
- [ ] I have validated the manifest with `python3 tools/bundle.py --nolint applications/Infrared/precir/manifest.yml bundle.zip`.

# AI usage disclosure (Fill this out)

- [x] Partially AI assisted.
- [ ] Fully AI generated.

Codex assisted with reconstructing the saved-profile 2.1 feature set from the surviving executable and the upstream human-written PrecIR Flipper port. It generated and reviewed portions of the profile persistence, calibration interface, BMP handling, transmission reliability changes, tests, and documentation. The project retains upstream protocol and porting work with attribution. Hardware behavior must be verified by the maintainer on labels they own or are authorized to manage.

# PrecIR pre-submission gates

- [ ] I captured and included at least one authentic, unmodified qFlipper screenshot.
- [ ] I tested the final catalog build on hardware I own or am authorized to operate.
- [ ] I resolved the documented catalog version-format discrepancy without mislabeling the source release.

# Safety and affiliation

PrecIR does not change checkout prices or retail databases. Users must not transmit to labels without authorization. PrecIR is an independent open-source project and is not affiliated with or endorsed by Pricer.

This pull request must remain a draft until the screenshot, fixed source commit, official SDK build, bundle validation, and authorized hardware test are complete.

# Reviewer Checklist (Don't fill this out)

- [ ] Bundle is valid.
- [ ] There are no obvious issues with the source code.
- [ ] I ran this application and verified its functionality.

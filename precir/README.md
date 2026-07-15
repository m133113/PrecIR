# PrecIR

PrecIR is a Flipper Zero application for communicating with compatible infrared Pricer electronic shelf labels. It transmits PP4 and PP16 frames through the stock infrared LEDs at a 1.25 MHz carrier.

Use PrecIR only with labels that you own or are explicitly authorized to manage. Changing store-owned labels without permission may be unlawful. PrecIR is an independent open-source project and is not affiliated with or endorsed by Pricer.

## Features

- Saves up to eight tag profiles.
- Stores each tag barcode, BMP path, display size, color mode, protocol, and page.
- Sends graphical images to 208 by 112 and 296 by 128 displays.
- Accepts uncompressed 24-bit and 32-bit BMP pixel data.
- Supports black and white, black and white with red, and experimental four-color encoding.
- Provides PP4 and PP16 protocol choices.
- Tests sixteen white-screen configurations and saves the working selection.
- Clears a tag with its saved configuration.
- Sends data to supported segmented displays.
- Shows the active configuration and transmission progress.
- Allows safe cancellation after the current frame.

## Hardware

The stock Flipper Zero transmitter is sufficient. No ESP32 is required. Aim the top infrared window directly at the label receiver and keep it steady until transmission finishes. Short range, dim ambient lighting, and a charged Flipper generally improve reliability.

The label must use a compatible Pricer infrared protocol and have working batteries. PrecIR does not support unrelated radio, Bluetooth, or NFC shelf-label systems.

The stock Flipper infrared receiver is designed for approximately 38 kHz remote-control signals and cannot receive or analyze the 1.25 MHz PrecIR carrier. PrecIR is transmit-only on stock hardware.

## Basic use

1. Open PrecIR from Apps, then Infrared.
2. Add a tag and enter its complete 17-character Pricer barcode.
3. Choose an image or open Test Clear to find a working display configuration.
4. During Test Clear, wait for the label to react before saving or trying the next selection.
5. Use Send Saved Image after assigning a compatible BMP.
6. Keep the Flipper aimed at the label through the entire transfer and allow additional time for the e-paper refresh.

Test Clear results are specific to the label model. A selection that works for one label must not be assumed to work for every label.

## Images

Use an uncompressed 24-bit or 32-bit BMP. Artwork prepared at the label's native resolution gives the most predictable result. Simple black, white, and red artwork is usually clearer and transfers with fewer compressed frames than photographic images.

If a saved image is moved or deleted, choose it again from the tag profile. The app saves a BMP path only after the image decodes successfully.

## Saved data

Profiles are stored on the Flipper in the application's private data directory. Each profile contains the barcode, BMP path, display settings, protocol, and display page. Invalid or corrupted profile data is rejected rather than used for transmission.

## Limitations

- Compatibility is limited to supported infrared Pricer label generations.
- A successful transmission does not prove that a label has working batteries or an intact display.
- E-paper refresh can continue after the infrared transfer ends.
- Four-color support is experimental and depends on the label firmware.
- PrecIR cannot discover a label or read its barcode over infrared.

## Credits and license

PrecIR protocol research was published by Furrtek. The Flipper port was started by jarhed and extended by PrecIR contributors. Version 2.1.1 reconstructs the saved-profile release from the upstream source, the surviving executable, and recorded behavior.

PrecIR is distributed under the GNU General Public License version 3. Source, license text, build instructions, and reconstruction notes are available in the public repository.

# Tag compatibility reports

PrecIR compatibility is model-specific. A Pricer brand name, enclosure shape, or
display size alone does not prove that a label uses the same optical protocol,
page layout, plane encoding, or calibration settings as another label.

Use PrecIR only with electronic shelf labels that you own or have explicit
permission to operate. Do not test labels installed in stores or other managed
environments without the owner's authorization. Updating a display does not
change the price or product record in a retailer's backend system.

## Recorded hardware result

This is the only model-specific physical result currently recorded by the
project. It is not a claim of broad support for every SmartTAG, Pricer label, or
label with the same resolution.

| Manufacturer | Exact model | Display | Planes | Protocol | Page | Test Clear | Recorded result |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Pricer | SmartTAG HD Large Red | 296 x 128 | Two | PP4 | 0 | Selection 1 | Selection 1 produced a successful clear on the reported label |

The successful selection maps to `296x128`, two planes, PP4, page 0. Treat it
as a starting point only for the exact model above. The report does not establish
support for other hardware revisions, and it does not establish that every unit
will work despite depleted batteries, optical damage, or different firmware.
The result was reported during development of the saved-profile release; the
reconstructed 2.1.1 build still needs independent physical revalidation on this
model. Build/API verification is not a substitute for that hardware test.

## Submit a result

Open a [tag compatibility report](https://github.com/m133113/PrecIR/issues/new?template=tag-compatibility.yml)
and include one result per exact model and hardware revision when possible. A
useful report records:

- Manufacturer and exact model or part number.
- Barcode **format** (prefix, character count, and symbology if known), not a
  complete unique barcode that you do not want to publish.
- Display dimensions and color or plane type.
- Flipper firmware name/version and PrecIR version.
- PP4 or PP16, page, and Test Clear selection.
- Whether the result was repeatable, intermittent, partial, or produced no
  visible response.
- Optional photographs or video of hardware you are authorized to test. Remove
  store details, serial numbers, barcodes, people, and other private information.
- Any relevant conditions such as approximate aiming distance, ambient light,
  battery replacement, and BMP format.

Both successful and unsuccessful reports are useful, but a negative result is
not conclusive unless battery condition, alignment, and image/configuration
details are known. PrecIR transmits without receiving an acknowledgement from
the label, and e-paper may take additional time to refresh.

## Interpreting reports

- **Successful:** the intended full update was visible and repeatable.
- **Intermittent:** the same configuration worked only on some attempts.
- **Partial:** the label responded, but the frame or colors were incomplete.
- **No response:** no visible update was observed; this does not by itself prove
  protocol incompatibility.

Project maintainers may ask for clarification before adding an issue result to
this table. Entries should describe observed behavior, not inferred support for
an entire product family.

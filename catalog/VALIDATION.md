# Catalog validation procedure

The prepared `manifest.yml` is a source-repository template. After the final source commit and authentic qFlipper screenshot exist:

1. Resolve the documented `major.minor` version rule versus the current validator's observed acceptance of `2.1.1`; keep the chosen catalog version truthful and reviewer-approved.
2. Replace both conspicuous placeholders.
3. Copy the manifest into a fork of `flipperdevices/flipper-application-catalog` at `applications/Infrared/precir/manifest.yml`.
4. Run the official bundler from that catalog checkout.

## Windows PowerShell

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r tools\requirements.txt

$env:UFBT_HOME = Join-Path (Get-Location) "venv\ufbt"
ufbt update

python tools\bundle.py --nolint applications\Infrared\precir\manifest.yml bundle.zip
```

## Linux, macOS, or WSL

```text
python3 -m venv venv
source venv/bin/activate
pip install -r tools/requirements.txt

export UFBT_HOME="$PWD/venv/ufbt"
ufbt update

python3 tools/bundle.py --nolint applications/Infrared/precir/manifest.yml bundle.zip
```

`--nolint` skips only the separate lint phase; the bundler still clones the pinned public commit, resolves the selected `precir` subdirectory, validates metadata and media, and builds the FAP. Run `ufbt lint` against the final app source separately as well.

A nonzero result is a blocker. Do not open the catalog pull request until the exact manifest proposed for submission completes successfully and the project owner approves submission.

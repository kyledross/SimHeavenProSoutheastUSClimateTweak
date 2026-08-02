# Fix Southeastern US Climate in SimHeaven

This project contains a small script that tweaks the SimHeaven climate ranges
for the southeastern United States. It changes the climate maps north of
approximately 32.5°N so tropical vegetation is not rendered in areas that are
too far north.

## Requirements

- Python 3
- Pillow
- A backup of the original climate map files

## Installation

Create and activate a virtual environment, then install Pillow:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install pillow
```

On Windows, activate the environment with:

```powershell
.venv\Scripts\Activate.ps1
```

## Usage

1. Back up the files in your SimHeaven Maps/Maps_Vegetation directory.
2. With the virtual environment activated, run:

   ```bash
   python FixClimate.py
   ```

By default, the script reads the X-Plane installation path from
`~/.x-plane/x-plane_install_12.txt` and then modifies:

```text
Custom Scenery/simHeaven_X-WORLD-Pro_Library/Maps/Maps_Vegetation/
```

If that installation file is unavailable, the script processes the current
directory instead. In that case, run it from a directory containing all four
of these files:

```text
climate_zones.png
climate_zone_vhot.png
climate_zone_wrm.png
climate_zone_tmp.png
```

The script overwrites the original PNG files. Restore your backup if you need
to undo the change.

## Disclaimer and trademarks

This project is an independent, unofficial modification utility. The author
has no affiliation with, sponsorship from, endorsement by, or other
relationship with the authors or maintainers of SimHeaven. SimHeaven and
other names or marks mentioned in this project are used only for reference
and identification; all trademarks belong to their respective owners.

## License

Copyright 2026 Kyle D. Ross
Licensed under the Apache License, Version 2.0. See [LICENSE](LICENSE) for
the full license text.

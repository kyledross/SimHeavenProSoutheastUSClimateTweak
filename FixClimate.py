# Copyright 2026 Kyle D. Ross
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

from PIL import Image
import os

# Geographic bounding box: Charleston, SC to Vicksburg, MS and everything NORTH
# Line runs roughly along Latitude ~32.5°N.
# Covers Longitudes from -91.0°W (West of Vicksburg) to -79.0°W (East of Charleston).

LAT_SOUTH = 32.5   # Southern boundary (Charleston to Vicksburg line)
LAT_NORTH = 90.0   # Extends all the way North to cover the rest of North America
LON_WEST  = -91.0  # Just west of Vicksburg, MS
LON_EAST  = -79.0  # Just east of Charleston, SC


def lat_lon_to_pixel(lat, lon, width, height):
    """Converts Lat/Lon coordinates to Pixel X, Y on an Equirectangular projection."""
    x = int(((lon + 180.0) / 360.0) * width)
    y = int(((90.0 - lat) / 180.0) * height)
    # Clamp pixel values within image bounds
    x = max(0, min(width - 1, x))
    y = max(0, min(height - 1, y))
    return x, y


def modify_climate_maps(folder_path="."):
    zones_path = os.path.join(folder_path, "climate_zones.png")
    vhot_path  = os.path.join(folder_path, "climate_zone_vhot.png")
    wrm_path   = os.path.join(folder_path, "climate_zone_wrm.png")  # Added wrm map
    tmp_path   = os.path.join(folder_path, "climate_zone_tmp.png")

    img_zones = Image.open(zones_path).convert("RGB")
    img_vhot  = Image.open(vhot_path).convert("L")
    img_wrm   = Image.open(wrm_path).convert("L")
    img_tmp   = Image.open(tmp_path).convert("L")

    width, height = img_zones.size
    x_min, y_max = lat_lon_to_pixel(LAT_SOUTH, LON_WEST, width, height)
    x_max, y_min = lat_lon_to_pixel(LAT_NORTH, LON_EAST, width, height)

    # Sample green temperate color from ~40°N, -84°W
    sample_x, sample_y = lat_lon_to_pixel(40.0, -84.0, width, height)
    temperate_color = img_zones.getpixel((sample_x, sample_y))

    pix_zones = img_zones.load()
    pix_vhot  = img_vhot.load()
    pix_wrm   = img_wrm.load()
    pix_tmp   = img_tmp.load()

    for y in range(y_min, y_max + 1):
        for x in range(x_min, x_max + 1):
            pix_zones[x, y] = temperate_color
            pix_vhot[x, y]  = 0    # Black out vhot
            pix_wrm[x, y]   = 0    # Black out wrm
            pix_tmp[x, y]   = 255  # Force white in temperate

    # Overwrite originals directly (make sure you have backups saved somewhere!)
    img_zones.save(zones_path)
    img_vhot.save(vhot_path)
    img_wrm.save(wrm_path)
    img_tmp.save(tmp_path)

    print("Successfully updated climate maps!")


if __name__ == "__main__":
    # Point this to your SimHeaven Maps folder if running from elsewhere
    from pathlib import Path

    INSTALL_FILE = Path.home() / ".x-plane/x-plane_install_12.txt"

    try:
        with open(INSTALL_FILE, 'r') as f:
            xplane_path = Path(f.read().strip())
        maps_path = xplane_path / "Custom Scenery/simHeaven_X-WORLD-Pro_Library/Maps/Maps_Vegetation"
        modify_climate_maps(str(maps_path))
    except FileNotFoundError:
        print(f"Error: Install file not found at {INSTALL_FILE}")
        modify_climate_maps(".")
    except Exception as e:
        print(f"Error reading install file: {e}")
        modify_climate_maps(".")

"""Constants for the BORA dryer integration."""
from __future__ import annotations

from datetime import timedelta

DOMAIN = "bora_dryer"
# Keep in sync with manifest.json "version" (tests/test_metadata.py checks it).
VERSION = "0.10.0-beta.1"

DEFAULT_HOST = "192.168.1.100"
DEFAULT_NAME = "BORA"

SCAN_INTERVAL = timedelta(seconds=60)
HTTP_TIMEOUT = 8

# Vendor warns at 300h on the device display; surface in HA earlier.
FILTER_LIFETIME_HOURS = 300
DEFAULT_FILTER_DUE_HOURS = 280
MIN_FILTER_DUE_HOURS = 100
MAX_FILTER_DUE_HOURS = 300

# Options keys
CONF_POWER_SWITCH = "power_switch_entity_id"
CONF_POWER_SENSOR = "power_sensor_entity_id"
CONF_ENERGY_SENSOR = "energy_sensor_entity_id"
CONF_TEMPERATURE_SENSOR = "temperature_sensor_entity_id"
CONF_HUMIDITY_SENSOR = "humidity_sensor_entity_id"
CONF_FILTER_DUE_HOURS = "filter_due_hours"
CONF_FILTER_NOTIFY = "filter_notify"

# Whether to raise a persistent notification when the filter is due.
DEFAULT_FILTER_NOTIFY = True

# Camera caches the BMP→PNG conversion for this long.
CAMERA_CACHE_SECONDS = 5
# While new fetches fail, the last picture is shown for this long after it was
# fetched; an older screen would misrepresent what the dryer is doing.
CAMERA_STALE_SECONDS = 300

from __future__ import annotations

DOMAIN = "cs2ha"

CONF_NAME = "name"
CONF_GSI_TOKEN = "gsi_token"
CONF_AUTO_GENERATE_TOKEN = "auto_generate_token"
CONF_USE_SPECTATED_PLAYER_DATA = "use_spectated_player_data"
CONF_LOW_HEALTH_THRESHOLD = "low_health_threshold"
CONF_LOW_AMMO_THRESHOLD = "low_ammo_threshold"
CONF_ESTIMATE_TIMERS = "estimate_timers"
CONF_WEBHOOK_ID = "webhook_id"

DEFAULT_NAME = "Counter Strike 2 Stats"
DEFAULT_LOW_HEALTH_THRESHOLD = 30
DEFAULT_LOW_AMMO_THRESHOLD = 5
DEFAULT_ESTIMATE_TIMERS = False

CFG_DOWNLOAD_PATH = "/api/cs2ha/gsi_config.cfg"
CFG_DOWNLOAD_LINK_TTL_MINUTES = 5

PLATFORMS = ["sensor", "binary_sensor", "switch"]

DEVICE_BRIDGE = "bridge"
DEVICE_PLAYER = "player"
DEVICE_SPECTATED = "spectated"
DEVICE_ROUND = "round"
DEVICE_CT = "ct"
DEVICE_T = "t"


from __future__ import annotations

from typing import Any

from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant

from .const import CONF_GSI_TOKEN, CONF_WEBHOOK_ID
from .runtime import Cs2HaRuntime

REDACTED = "**REDACTED**"


async def async_get_config_entry_diagnostics(
    hass: HomeAssistant,
    entry: ConfigEntry,
) -> dict[str, Any]:
    runtime: Cs2HaRuntime = entry.runtime_data

    return {
        "entry": {
            "title": entry.title,
            "data": _redact_sensitive_values(dict(entry.data)),
            "options": dict(entry.options),
        },
        "runtime": {
            "steam_id": _redact_steam_id(runtime.steam_id),
            "payload_counter": runtime.payload_counter,
            "last_bomb_event": runtime.last_bomb_event,
            "blocks_seen": runtime.derived_state.get("blocks_seen", "none"),
            "known_blocks": runtime.derived_state.get("known_blocks", "none"),
            "timer_source": runtime.derived_state.get("timer_source", "unknown"),
            "phase_timer_available": runtime.derived_state.get("phase_timer_available", "OFF"),
            "bomb_timer_available": runtime.derived_state.get("bomb_timer_available", "OFF"),
        },
    }


def _redact_sensitive_values(values: dict[str, Any]) -> dict[str, Any]:
    redacted = dict(values)
    for key in [CONF_GSI_TOKEN, CONF_WEBHOOK_ID]:
        if key in redacted:
            redacted[key] = REDACTED

    return redacted


def _redact_steam_id(value: str) -> str:
    if not value or value == "unknown":
        return "unknown"

    return REDACTED


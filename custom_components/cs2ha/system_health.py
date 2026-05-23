from __future__ import annotations

from homeassistant.core import HomeAssistant

from .const import DOMAIN
from .runtime import Cs2HaRuntime


async def async_register(hass: HomeAssistant, register) -> None:
    register.async_register_info(system_health_info)


async def system_health_info(hass: HomeAssistant) -> dict:
    entries = hass.config_entries.async_entries(DOMAIN)
    if not entries:
        return {"configured": False}

    runtime: Cs2HaRuntime = entries[0].runtime_data
    return {
        "configured": True,
        "payload_counter": runtime.payload_counter,
        "blocks_seen": runtime.derived_state.get("blocks_seen", "none"),
        "timer_source": runtime.derived_state.get("timer_source", "unknown"),
    }


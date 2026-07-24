from __future__ import annotations

import logging
from typing import TYPE_CHECKING, Any

from homeassistant.helpers import config_validation as cv

if TYPE_CHECKING:
    from aiohttp import web
    from homeassistant.config_entries import ConfigEntry
    from homeassistant.core import HomeAssistant

from .const import CONF_WEBHOOK_ID, DOMAIN, PLATFORMS
from .runtime import Cs2HaRuntime

_LOGGER = logging.getLogger(__name__)

CONFIG_SCHEMA = cv.config_entry_only_config_schema(DOMAIN)


async def async_setup(hass: "HomeAssistant", config: dict) -> bool:
    from .http import Cs2HaConfigView

    hass.http.register_view(Cs2HaConfigView())
    return True


async def async_setup_entry(hass: "HomeAssistant", entry: "ConfigEntry") -> bool:
    from homeassistant.components import webhook

    runtime = Cs2HaRuntime(entry_id=entry.entry_id, options={**entry.data, **entry.options})
    entry.runtime_data = runtime

    webhook.async_register(
        hass,
        DOMAIN,
        "Counter Strike 2 Stats Game State Integration",
        entry.data[CONF_WEBHOOK_ID],
        _handle_webhook,
        local_only=True,
        allowed_methods={"POST"},
    )

    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    return True


async def async_unload_entry(hass: "HomeAssistant", entry: "ConfigEntry") -> bool:
    from homeassistant.components import webhook

    unload_ok = await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
    if unload_ok:
        webhook.async_unregister(hass, entry.data[CONF_WEBHOOK_ID])

    return unload_ok


async def _handle_webhook(hass: "HomeAssistant", webhook_id: str, request: "web.Request") -> Any:
    from aiohttp import web

    entry = _find_entry_by_webhook_id(hass, webhook_id)
    if entry is None:
        return web.json_response({"ok": False, "error": "unknown_webhook"}, status=404)

    try:
        payload = await request.json()
    except ValueError:
        return web.json_response({"ok": False, "error": "invalid_json"}, status=400)

    runtime: Cs2HaRuntime = entry.runtime_data
    accepted, reason, events = runtime.handle_payload(payload)
    if not accepted:
        status = 401 if reason == "unauthorized" else 422
        _LOGGER.debug("Rejected CS2 GSI payload: %s", reason)
        return web.json_response({"ok": False, "error": reason}, status=status)

    for event in events:
        hass.bus.async_fire(f"{DOMAIN}_{event['type']}", event)

    return web.json_response({"ok": True})


def _find_entry_by_webhook_id(hass: "HomeAssistant", webhook_id: str) -> "ConfigEntry | None":
    for entry in hass.config_entries.async_entries(DOMAIN):
        if entry.data.get(CONF_WEBHOOK_ID) == webhook_id:
            return entry

    return None

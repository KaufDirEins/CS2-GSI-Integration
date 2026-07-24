from __future__ import annotations

from aiohttp import web
from homeassistant.components.http import HomeAssistantView
from homeassistant.core import HomeAssistant
from homeassistant.helpers.network import NoURLAvailableError, get_url

from .const import CFG_DOWNLOAD_PATH, CONF_GSI_TOKEN, CONF_WEBHOOK_ID, DOMAIN
from .core.gsi_config import (
    CONFIG_FILE_NAME,
    CONFIG_NO_TOKEN_FILE_NAME,
    build_game_state_config,
)


class Cs2HaConfigView(HomeAssistantView):
    url = CFG_DOWNLOAD_PATH
    name = "api:cs2ha:gsi_config"
    requires_auth = True

    async def get(self, request: web.Request) -> web.Response:
        hass: HomeAssistant = request.app["hass"]
        entry = next(iter(hass.config_entries.async_entries(DOMAIN)), None)
        if entry is None:
            return web.Response(
                status=404,
                text="Counter Strike 2 Stats entry not found",
            )

        include_token = request.query.get("token", "1") != "0"
        token = entry.data.get(CONF_GSI_TOKEN, "") if include_token else ""
        uri = _build_webhook_url(hass, entry.data[CONF_WEBHOOK_ID])
        file_name = CONFIG_FILE_NAME if include_token else CONFIG_NO_TOKEN_FILE_NAME
        cfg = build_game_state_config(uri=uri, token=token)

        return web.Response(
            body=cfg,
            content_type="text/plain",
            headers={
                "Content-Disposition": f'attachment; filename="{file_name}"',
                "Cache-Control": "no-store",
            },
        )


def _build_webhook_url(hass: HomeAssistant, webhook_id: str) -> str:
    try:
        base_url = get_url(hass, prefer_external=False)
    except NoURLAvailableError:
        base_url = "http://homeassistant.local:8123"

    return f"{base_url}/api/webhook/{webhook_id}"

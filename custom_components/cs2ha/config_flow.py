from __future__ import annotations

from datetime import timedelta
from typing import Any

import voluptuous as vol
from homeassistant import config_entries
from homeassistant.components import webhook
from homeassistant.components.http.auth import async_sign_path
from homeassistant.core import callback
from homeassistant.helpers.network import NoURLAvailableError, get_url

from .const import (
    CFG_DOWNLOAD_LINK_TTL_MINUTES,
    CFG_DOWNLOAD_PATH,
    CONF_AUTO_GENERATE_TOKEN,
    CONF_ESTIMATE_TIMERS,
    CONF_GSI_TOKEN,
    CONF_LOW_AMMO_THRESHOLD,
    CONF_LOW_HEALTH_THRESHOLD,
    CONF_NAME,
    CONF_USE_SPECTATED_PLAYER_DATA,
    CONF_WEBHOOK_ID,
    DEFAULT_ESTIMATE_TIMERS,
    DEFAULT_LOW_AMMO_THRESHOLD,
    DEFAULT_LOW_HEALTH_THRESHOLD,
    DEFAULT_NAME,
    DOMAIN,
)
from .core.token import generate_gsi_token


class Cs2HaConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    VERSION = 1

    async def async_step_user(self, user_input: dict[str, Any] | None = None):
        await self.async_set_unique_id(DOMAIN)
        self._abort_if_unique_id_configured()

        if user_input is not None:
            token = user_input.get(CONF_GSI_TOKEN, "").strip()
            if user_input.get(CONF_AUTO_GENERATE_TOKEN, True) and not token:
                token = generate_gsi_token()

            data = {
                CONF_NAME: user_input[CONF_NAME],
                CONF_WEBHOOK_ID: webhook.async_generate_id(),
                CONF_GSI_TOKEN: token,
            }
            options = {
                CONF_USE_SPECTATED_PLAYER_DATA: user_input[
                    CONF_USE_SPECTATED_PLAYER_DATA
                ],
                CONF_LOW_HEALTH_THRESHOLD: user_input[CONF_LOW_HEALTH_THRESHOLD],
                CONF_LOW_AMMO_THRESHOLD: user_input[CONF_LOW_AMMO_THRESHOLD],
                CONF_ESTIMATE_TIMERS: user_input[CONF_ESTIMATE_TIMERS],
            }

            return self.async_create_entry(
                title=user_input[CONF_NAME],
                data=data,
                options=options,
            )

        return self.async_show_form(
            step_id="user",
            data_schema=_setup_schema(),
        )

    @staticmethod
    @callback
    def async_get_options_flow(config_entry):
        return Cs2HaOptionsFlow()


class Cs2HaOptionsFlow(config_entries.OptionsFlowWithReload):
    async def async_step_init(self, user_input: dict[str, Any] | None = None):
        entry = self.config_entry

        if user_input is not None:
            data_updates = {}
            token_action = user_input.pop("token_action")
            if token_action == "regenerate":
                data_updates[CONF_GSI_TOKEN] = generate_gsi_token()
                data_updates[CONF_WEBHOOK_ID] = webhook.async_generate_id()
            elif token_action == "disable":
                data_updates[CONF_GSI_TOKEN] = ""
            elif token_action == "enable_auto" and not entry.data.get(CONF_GSI_TOKEN):
                data_updates[CONF_GSI_TOKEN] = generate_gsi_token()

            if data_updates:
                self.hass.config_entries.async_update_entry(
                    entry,
                    data={**entry.data, **data_updates},
                )

            return self.async_create_entry(title="", data=user_input)

        expiration = timedelta(minutes=CFG_DOWNLOAD_LINK_TTL_MINUTES)
        try:
            base_url = get_url(self.hass, prefer_external=True)
        except NoURLAvailableError:
            base_url = "http://homeassistant.local:8123"

        signed_download_path = async_sign_path(
            self.hass,
            CFG_DOWNLOAD_PATH,
            expiration,
        )
        signed_no_token_path = async_sign_path(
            self.hass,
            f"{CFG_DOWNLOAD_PATH}?token=0",
            expiration,
        )
        base_url = base_url.rstrip("/")
        download_url = f"{base_url}{signed_download_path}"
        download_no_token_url = f"{base_url}{signed_no_token_path}"

        return self.async_show_form(
            step_id="init",
            data_schema=_options_schema(entry.options),
            description_placeholders={
                "download_url": download_url,
                "download_no_token_url": download_no_token_url,
            },
        )


def _setup_schema() -> vol.Schema:
    return vol.Schema(
        {
            vol.Required(CONF_NAME, default=DEFAULT_NAME): str,
            vol.Optional(CONF_GSI_TOKEN, default=""): str,
            vol.Required(CONF_AUTO_GENERATE_TOKEN, default=True): bool,
            vol.Required(CONF_USE_SPECTATED_PLAYER_DATA, default=True): bool,
            vol.Required(
                CONF_LOW_HEALTH_THRESHOLD,
                default=DEFAULT_LOW_HEALTH_THRESHOLD,
            ): vol.All(
                vol.Coerce(int),
                vol.Range(min=1, max=100),
            ),
            vol.Required(
                CONF_LOW_AMMO_THRESHOLD,
                default=DEFAULT_LOW_AMMO_THRESHOLD,
            ): vol.All(
                vol.Coerce(int),
                vol.Range(min=1, max=200),
            ),
            vol.Required(CONF_ESTIMATE_TIMERS, default=DEFAULT_ESTIMATE_TIMERS): bool,
        },
    )


def _options_schema(options: dict[str, Any]) -> vol.Schema:
    return vol.Schema(
        {
            vol.Required("token_action", default="keep"): vol.In(
                {
                    "keep": "Keep current token settings",
                    "regenerate": "Regenerate token and webhook URL",
                    "disable": "Disable token authentication",
                    "enable_auto": "Enable generated token if missing",
                },
            ),
            vol.Required(
                CONF_USE_SPECTATED_PLAYER_DATA,
                default=options.get(CONF_USE_SPECTATED_PLAYER_DATA, True),
            ): bool,
            vol.Required(
                CONF_LOW_HEALTH_THRESHOLD,
                default=options.get(
                    CONF_LOW_HEALTH_THRESHOLD,
                    DEFAULT_LOW_HEALTH_THRESHOLD,
                ),
            ): vol.All(vol.Coerce(int), vol.Range(min=1, max=100)),
            vol.Required(
                CONF_LOW_AMMO_THRESHOLD,
                default=options.get(
                    CONF_LOW_AMMO_THRESHOLD,
                    DEFAULT_LOW_AMMO_THRESHOLD,
                ),
            ): vol.All(vol.Coerce(int), vol.Range(min=1, max=200)),
            vol.Required(
                CONF_ESTIMATE_TIMERS,
                default=options.get(CONF_ESTIMATE_TIMERS, DEFAULT_ESTIMATE_TIMERS),
            ): bool,
        },
    )

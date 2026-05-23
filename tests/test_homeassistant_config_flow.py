import unittest

try:
    import pytest
    from homeassistant import config_entries
    from homeassistant.data_entry_flow import FlowResultType
    from pytest_homeassistant_custom_component.common import MockConfigEntry
except ModuleNotFoundError as exc:
    raise unittest.SkipTest("Home Assistant test dependencies are not installed") from exc

from custom_components.cs2ha.const import (
    CONF_GSI_TOKEN,
    CONF_LOW_AMMO_THRESHOLD,
    CONF_LOW_HEALTH_THRESHOLD,
    CONF_NAME,
    CONF_USE_SPECTATED_PLAYER_DATA,
    CONF_WEBHOOK_ID,
    DOMAIN,
)

pytestmark = pytest.mark.usefixtures("enable_custom_integrations")


async def test_config_flow_creates_entry(hass):
    result = await hass.config_entries.flow.async_init(
        DOMAIN,
        context={"source": config_entries.SOURCE_USER},
    )

    assert result["type"] == FlowResultType.FORM

    result = await hass.config_entries.flow.async_configure(
        result["flow_id"],
        {
            CONF_NAME: "Counter Strike 2 Stats",
            CONF_GSI_TOKEN: "",
            "auto_generate_token": True,
            CONF_USE_SPECTATED_PLAYER_DATA: True,
            CONF_LOW_HEALTH_THRESHOLD: 30,
            CONF_LOW_AMMO_THRESHOLD: 5,
        },
    )

    assert result["type"] == FlowResultType.CREATE_ENTRY
    assert result["title"] == "Counter Strike 2 Stats"
    assert result["data"][CONF_GSI_TOKEN]
    assert result["data"][CONF_WEBHOOK_ID]
    assert result["options"][CONF_USE_SPECTATED_PLAYER_DATA] is True


async def test_options_flow_can_regenerate_token(hass):
    entry = MockConfigEntry(
        domain=DOMAIN,
        title="Counter Strike 2 Stats",
        data={
            CONF_NAME: "Counter Strike 2 Stats",
            CONF_WEBHOOK_ID: "old-webhook",
            CONF_GSI_TOKEN: "old-token",
        },
        options={
            CONF_USE_SPECTATED_PLAYER_DATA: True,
            CONF_LOW_HEALTH_THRESHOLD: 30,
            CONF_LOW_AMMO_THRESHOLD: 5,
        },
    )
    entry.add_to_hass(hass)

    result = await hass.config_entries.options.async_init(entry.entry_id)
    assert result["type"] == FlowResultType.FORM

    result = await hass.config_entries.options.async_configure(
        result["flow_id"],
        {
            "token_action": "regenerate",
            CONF_USE_SPECTATED_PLAYER_DATA: False,
            CONF_LOW_HEALTH_THRESHOLD: 25,
            CONF_LOW_AMMO_THRESHOLD: 4,
        },
    )

    assert result["type"] == FlowResultType.CREATE_ENTRY
    assert entry.data[CONF_GSI_TOKEN] != "old-token"
    assert entry.data[CONF_WEBHOOK_ID] != "old-webhook"
    assert result["data"][CONF_USE_SPECTATED_PLAYER_DATA] is False

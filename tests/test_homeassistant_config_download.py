import unittest
from datetime import timedelta

try:
    import pytest
    from homeassistant.components.http.auth import async_sign_path
    from homeassistant.setup import async_setup_component
    from pytest_homeassistant_custom_component.common import MockConfigEntry
except ModuleNotFoundError as exc:
    raise unittest.SkipTest(
        "Home Assistant test dependencies are not installed"
    ) from exc

from custom_components.cs2ha.const import (
    CFG_DOWNLOAD_PATH,
    CONF_GSI_TOKEN,
    CONF_NAME,
    CONF_WEBHOOK_ID,
    DOMAIN,
)
from custom_components.cs2ha.http import Cs2HaConfigView

pytestmark = pytest.mark.usefixtures("enable_custom_integrations")


async def test_config_download_requires_authentication(hass, hass_client_no_auth):
    _add_entry(hass)
    assert await async_setup_component(hass, "http", {"http": {}})
    hass.http.register_view(Cs2HaConfigView())
    client = await hass_client_no_auth()

    response = await client.get(CFG_DOWNLOAD_PATH)

    assert response.status == 401


async def test_signed_config_download_includes_token(hass, hass_client_no_auth):
    _add_entry(hass)
    assert await async_setup_component(hass, "http", {"http": {}})
    hass.http.register_view(Cs2HaConfigView())
    client = await hass_client_no_auth()
    signed_path = async_sign_path(
        hass,
        CFG_DOWNLOAD_PATH,
        timedelta(minutes=5),
    )

    response = await client.get(signed_path)
    body = await response.text()

    assert response.status == 200
    assert '"token" "test-token"' in body
    assert "/api/webhook/test-webhook" in body


async def test_signed_no_token_download_omits_token(hass, hass_client_no_auth):
    _add_entry(hass)
    assert await async_setup_component(hass, "http", {"http": {}})
    hass.http.register_view(Cs2HaConfigView())
    client = await hass_client_no_auth()
    signed_path = async_sign_path(
        hass,
        f"{CFG_DOWNLOAD_PATH}?token=0",
        timedelta(minutes=5),
    )

    response = await client.get(signed_path)
    body = await response.text()

    assert response.status == 200
    assert '"auth"' not in body
    assert '"token"' not in body


async def test_expired_config_download_signature_is_rejected(hass, hass_client_no_auth):
    _add_entry(hass)
    assert await async_setup_component(hass, "http", {"http": {}})
    hass.http.register_view(Cs2HaConfigView())
    client = await hass_client_no_auth()
    expired_path = async_sign_path(
        hass,
        CFG_DOWNLOAD_PATH,
        timedelta(seconds=-1),
    )

    response = await client.get(expired_path)

    assert response.status == 401


def _add_entry(hass) -> None:
    MockConfigEntry(
        domain=DOMAIN,
        title="Counter Strike 2 Stats",
        data={
            CONF_NAME: "Counter Strike 2 Stats",
            CONF_WEBHOOK_ID: "test-webhook",
            CONF_GSI_TOKEN: "test-token",
        },
    ).add_to_hass(hass)

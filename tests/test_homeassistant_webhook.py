import json
import unittest

try:
    import pytest
    from pytest_homeassistant_custom_component.common import MockConfigEntry
except ModuleNotFoundError as exc:
    raise unittest.SkipTest(
        "Home Assistant test dependencies are not installed"
    ) from exc

from custom_components.cs2ha import _handle_webhook
from custom_components.cs2ha.const import (
    CONF_ESTIMATE_TIMERS,
    CONF_GSI_TOKEN,
    CONF_LOW_AMMO_THRESHOLD,
    CONF_LOW_HEALTH_THRESHOLD,
    CONF_NAME,
    CONF_USE_SPECTATED_PLAYER_DATA,
    CONF_WEBHOOK_ID,
    DOMAIN,
)
from custom_components.cs2ha.runtime import Cs2HaRuntime

pytestmark = pytest.mark.usefixtures("enable_custom_integrations")


class FakeRequest:
    def __init__(self, payload):
        self.payload = payload

    async def json(self):
        return self.payload


async def test_webhook_accepts_payload_with_valid_token(hass):
    entry = _add_entry(hass, token="secret-token")
    request = FakeRequest({
        "auth": {"token": "secret-token"},
        "provider": {"steamid": "111"},
    })

    response = await _handle_webhook(hass, "test-webhook", request)

    assert response.status == 200
    assert json.loads(response.text)["ok"] is True
    assert entry.runtime_data.payload_counter == 1


async def test_webhook_rejects_payload_without_required_token(hass):
    entry = _add_entry(hass, token="secret-token")
    request = FakeRequest({"provider": {"steamid": "111"}})

    response = await _handle_webhook(hass, "test-webhook", request)

    assert response.status == 401
    assert json.loads(response.text)["error"] == "unauthorized"
    assert entry.runtime_data.payload_counter == 0


async def test_webhook_accepts_payload_when_token_is_disabled(hass):
    entry = _add_entry(hass, token="")
    request = FakeRequest({"provider": {"steamid": "111"}})

    response = await _handle_webhook(hass, "test-webhook", request)

    assert response.status == 200
    assert json.loads(response.text)["ok"] is True
    assert entry.runtime_data.payload_counter == 1


def _add_entry(hass, token: str):
    data = {
        CONF_NAME: "Counter Strike 2 Stats",
        CONF_WEBHOOK_ID: "test-webhook",
        CONF_GSI_TOKEN: token,
    }
    options = {
        CONF_USE_SPECTATED_PLAYER_DATA: True,
        CONF_LOW_HEALTH_THRESHOLD: 30,
        CONF_LOW_AMMO_THRESHOLD: 5,
        CONF_ESTIMATE_TIMERS: False,
    }
    entry = MockConfigEntry(
        domain=DOMAIN,
        title="Counter Strike 2 Stats",
        data=data,
        options=options,
    )
    entry.runtime_data = Cs2HaRuntime(
        entry_id=entry.entry_id,
        options={**data, **options},
    )
    entry.add_to_hass(hass)
    return entry

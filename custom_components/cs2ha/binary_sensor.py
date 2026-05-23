from __future__ import annotations

from homeassistant.components.binary_sensor import BinarySensorEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .descriptions import BINARY_SENSOR_DESCRIPTIONS, Cs2HaBinarySensorDescription
from .entity import Cs2HaEntity
from .runtime import Cs2HaRuntime


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    runtime: Cs2HaRuntime = entry.runtime_data
    async_add_entities(Cs2HaBinarySensor(runtime, entry, description) for description in BINARY_SENSOR_DESCRIPTIONS)


class Cs2HaBinarySensor(Cs2HaEntity, BinarySensorEntity):
    entity_description: Cs2HaBinarySensorDescription

    @property
    def is_on(self) -> bool | None:
        value = self.runtime.derived_state.get(self.entity_description.key)
        if value is None:
            return None

        return value == "ON" or value is True


from __future__ import annotations

from datetime import datetime

from homeassistant.components.sensor import SensorEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .descriptions import SENSOR_DESCRIPTIONS, Cs2HaSensorDescription
from .entity import Cs2HaEntity
from .runtime import Cs2HaRuntime


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    runtime: Cs2HaRuntime = entry.runtime_data
    async_add_entities(Cs2HaSensor(runtime, entry, description) for description in SENSOR_DESCRIPTIONS)


class Cs2HaSensor(Cs2HaEntity, SensorEntity):
    entity_description: Cs2HaSensorDescription

    @property
    def native_value(self):
        value = self.runtime.derived_state.get(self.entity_description.key)
        if self.entity_description.device_class and self.entity_description.device_class.value == "timestamp":
            return _parse_timestamp(value)

        return value


def _parse_timestamp(value):
    if not value or value == "None":
        return None

    if isinstance(value, datetime):
        return value

    try:
        return datetime.fromisoformat(str(value))
    except ValueError:
        return None


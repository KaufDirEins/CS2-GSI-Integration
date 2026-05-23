from __future__ import annotations

from dataclasses import dataclass

from homeassistant.components.switch import SwitchEntity, SwitchEntityDescription
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import EntityCategory
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .const import CONF_USE_SPECTATED_PLAYER_DATA, DEVICE_SPECTATED
from .entity import Cs2HaEntity
from .runtime import Cs2HaRuntime


@dataclass(frozen=True, kw_only=True)
class Cs2HaSwitchDescription(SwitchEntityDescription):
    device_group: str = DEVICE_SPECTATED


USE_SPECTATED_PLAYER_SWITCH = Cs2HaSwitchDescription(
    key="use_spectated_player_data",
    translation_key="use_spectated_player_data",
    entity_category=EntityCategory.CONFIG,
)


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    runtime: Cs2HaRuntime = entry.runtime_data
    async_add_entities([Cs2HaSpectatedPlayerSwitch(runtime, entry, USE_SPECTATED_PLAYER_SWITCH)])


class Cs2HaSpectatedPlayerSwitch(Cs2HaEntity, SwitchEntity):
    entity_description: Cs2HaSwitchDescription

    @property
    def is_on(self) -> bool:
        return bool(self.runtime.options.get(CONF_USE_SPECTATED_PLAYER_DATA, True))

    async def async_turn_on(self, **kwargs) -> None:
        self.runtime.set_use_spectated_player_data(True)
        self.hass.config_entries.async_update_entry(
            self.entry,
            options={**self.entry.options, CONF_USE_SPECTATED_PLAYER_DATA: True},
        )

    async def async_turn_off(self, **kwargs) -> None:
        self.runtime.set_use_spectated_player_data(False)
        self.hass.config_entries.async_update_entry(
            self.entry,
            options={**self.entry.options, CONF_USE_SPECTATED_PLAYER_DATA: False},
        )


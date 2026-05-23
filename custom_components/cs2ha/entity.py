from __future__ import annotations

from homeassistant.helpers.entity import DeviceInfo, Entity

from .const import (
    DEVICE_BRIDGE,
    DEVICE_CT,
    DEVICE_PLAYER,
    DEVICE_ROUND,
    DEVICE_SPECTATED,
    DEVICE_T,
    DOMAIN,
)

DEVICE_NAMES = {
    DEVICE_BRIDGE: "Counter Strike 2 Stats Bridge",
    DEVICE_PLAYER: "Counter Strike 2 Stats",
    DEVICE_SPECTATED: "Counter Strike 2 Stats Spectated",
    DEVICE_ROUND: "Counter Strike 2 Stats Round",
    DEVICE_CT: "Counter Strike 2 Stats CT",
    DEVICE_T: "Counter Strike 2 Stats T",
}


class Cs2HaEntity(Entity):
    _attr_has_entity_name = True
    _attr_should_poll = False

    def __init__(self, runtime, entry, description) -> None:
        self.runtime = runtime
        self.entry = entry
        self.entity_description = description
        self._attr_unique_id = f"{entry.entry_id}_{description.key}"
        self._remove_listener = None

    @property
    def device_info(self) -> DeviceInfo:
        device_group = getattr(self.entity_description, "device_group", DEVICE_BRIDGE)
        return DeviceInfo(
            identifiers={(DOMAIN, self.entry.entry_id, device_group)},
            name=DEVICE_NAMES.get(device_group, "Counter Strike 2 Stats"),
            manufacturer="Counter Strike 2 Stats",
            model="Native Integration",
        )

    async def async_added_to_hass(self) -> None:
        self._remove_listener = self.runtime.add_listener(self.async_write_ha_state)

    async def async_will_remove_from_hass(self) -> None:
        if self._remove_listener:
            self._remove_listener()
            self._remove_listener = None

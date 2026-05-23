from __future__ import annotations

from dataclasses import dataclass

from homeassistant.components.binary_sensor import BinarySensorEntityDescription
from homeassistant.components.sensor import SensorDeviceClass, SensorEntityDescription, SensorStateClass
from homeassistant.const import EntityCategory, UnitOfTime

from .const import DEVICE_BRIDGE, DEVICE_CT, DEVICE_PLAYER, DEVICE_ROUND, DEVICE_SPECTATED, DEVICE_T


@dataclass(frozen=True, kw_only=True)
class Cs2HaSensorDescription(SensorEntityDescription):
    device_group: str = DEVICE_ROUND


@dataclass(frozen=True, kw_only=True)
class Cs2HaBinarySensorDescription(BinarySensorEntityDescription):
    device_group: str = DEVICE_ROUND


SENSOR_DESCRIPTIONS = [
    Cs2HaSensorDescription(key="last_update", translation_key="last_update", device_class=SensorDeviceClass.TIMESTAMP, entity_category=EntityCategory.DIAGNOSTIC, icon="mdi:clock-outline"),
    Cs2HaSensorDescription(key="payload_counter", translation_key="payload_counter", state_class=SensorStateClass.MEASUREMENT, entity_category=EntityCategory.DIAGNOSTIC, icon="mdi:counter"),
    Cs2HaSensorDescription(key="blocks_seen", translation_key="blocks_seen", entity_category=EntityCategory.DIAGNOSTIC, icon="mdi:cube-scan"),
    Cs2HaSensorDescription(key="known_blocks", translation_key="known_blocks", entity_category=EntityCategory.DIAGNOSTIC, icon="mdi:cube"),
    Cs2HaSensorDescription(key="provider_steamid", translation_key="provider_steamid", entity_category=EntityCategory.DIAGNOSTIC, icon="mdi:identifier"),
    Cs2HaSensorDescription(key="reported_player_name", translation_key="reported_player_name", device_group=DEVICE_SPECTATED, entity_category=EntityCategory.DIAGNOSTIC, icon="mdi:account"),
    Cs2HaSensorDescription(key="reported_player_steamid", translation_key="reported_player_steamid", device_group=DEVICE_SPECTATED, entity_category=EntityCategory.DIAGNOSTIC, icon="mdi:identifier"),
    Cs2HaSensorDescription(key="player_data_source", translation_key="player_data_source", device_group=DEVICE_SPECTATED, entity_category=EntityCategory.DIAGNOSTIC, icon="mdi:database"),
    Cs2HaSensorDescription(key="spectated_player_data_source", translation_key="spectated_player_data_source", device_group=DEVICE_SPECTATED, entity_category=EntityCategory.DIAGNOSTIC, icon="mdi:database"),
    Cs2HaSensorDescription(key="timer_source", translation_key="timer_source", entity_category=EntityCategory.DIAGNOSTIC, icon="mdi:timer-sand"),
    Cs2HaSensorDescription(key="map_name", translation_key="map_name", icon="mdi:map"),
    Cs2HaSensorDescription(key="map_mode", translation_key="map_mode", icon="mdi:gamepad-variant"),
    Cs2HaSensorDescription(key="map_phase", translation_key="map_phase", icon="mdi:flag-triangle"),
    Cs2HaSensorDescription(key="map_round", translation_key="map_round", state_class=SensorStateClass.MEASUREMENT, icon="mdi:counter"),
    Cs2HaSensorDescription(key="round_phase", translation_key="round_phase", icon="mdi:clock-fast"),
    Cs2HaSensorDescription(key="round_win_team", translation_key="round_win_team", icon="mdi:trophy"),
    Cs2HaSensorDescription(key="phase", translation_key="phase", icon="mdi:flag"),
    Cs2HaSensorDescription(key="phase_ends_in_seconds", translation_key="phase_ends_in_seconds", native_unit_of_measurement=UnitOfTime.SECONDS, state_class=SensorStateClass.MEASUREMENT, icon="mdi:timer-outline"),
    Cs2HaSensorDescription(key="phase_ends_at", translation_key="phase_ends_at", device_class=SensorDeviceClass.TIMESTAMP, icon="mdi:clock-end"),
    Cs2HaSensorDescription(key="scoreline", translation_key="scoreline", icon="mdi:scoreboard"),
    Cs2HaSensorDescription(key="ct_score", translation_key="ct_score", device_group=DEVICE_CT, state_class=SensorStateClass.MEASUREMENT, icon="mdi:shield-star"),
    Cs2HaSensorDescription(key="t_score", translation_key="t_score", device_group=DEVICE_T, state_class=SensorStateClass.MEASUREMENT, icon="mdi:sword-cross"),
    Cs2HaSensorDescription(key="ct_alive", translation_key="ct_alive", device_group=DEVICE_CT, state_class=SensorStateClass.MEASUREMENT, icon="mdi:account-multiple"),
    Cs2HaSensorDescription(key="t_alive", translation_key="t_alive", device_group=DEVICE_T, state_class=SensorStateClass.MEASUREMENT, icon="mdi:account-multiple"),
    Cs2HaSensorDescription(key="ct_health_total", translation_key="ct_health_total", device_group=DEVICE_CT, state_class=SensorStateClass.MEASUREMENT, icon="mdi:heart-multiple"),
    Cs2HaSensorDescription(key="t_health_total", translation_key="t_health_total", device_group=DEVICE_T, state_class=SensorStateClass.MEASUREMENT, icon="mdi:heart-multiple"),
    Cs2HaSensorDescription(key="alive_total", translation_key="alive_total", state_class=SensorStateClass.MEASUREMENT, icon="mdi:account-group"),
    Cs2HaSensorDescription(key="alive_advantage", translation_key="alive_advantage", state_class=SensorStateClass.MEASUREMENT, icon="mdi:scale-balance"),
    Cs2HaSensorDescription(key="clutch_state", translation_key="clutch_state", icon="mdi:alert-octagon"),
    Cs2HaSensorDescription(key="player_name", translation_key="player_name", device_group=DEVICE_PLAYER, icon="mdi:account"),
    Cs2HaSensorDescription(key="player_team", translation_key="player_team", device_group=DEVICE_PLAYER, icon="mdi:account-group"),
    Cs2HaSensorDescription(key="player_activity", translation_key="player_activity", device_group=DEVICE_PLAYER, icon="mdi:run"),
    Cs2HaSensorDescription(key="health", translation_key="health", device_group=DEVICE_PLAYER, state_class=SensorStateClass.MEASUREMENT, icon="mdi:heart"),
    Cs2HaSensorDescription(key="armor", translation_key="armor", device_group=DEVICE_PLAYER, state_class=SensorStateClass.MEASUREMENT, icon="mdi:shield"),
    Cs2HaSensorDescription(key="money", translation_key="money", device_group=DEVICE_PLAYER, state_class=SensorStateClass.MEASUREMENT, icon="mdi:cash"),
    Cs2HaSensorDescription(key="equipment_value", translation_key="equipment_value", device_group=DEVICE_PLAYER, state_class=SensorStateClass.MEASUREMENT, icon="mdi:diamond-stone"),
    Cs2HaSensorDescription(key="flashed_percent", translation_key="flashed_percent", device_group=DEVICE_PLAYER, state_class=SensorStateClass.MEASUREMENT, icon="mdi:eye-off"),
    Cs2HaSensorDescription(key="burning_percent", translation_key="burning_percent", device_group=DEVICE_PLAYER, state_class=SensorStateClass.MEASUREMENT, icon="mdi:fire"),
    Cs2HaSensorDescription(key="smoked_percent", translation_key="smoked_percent", device_group=DEVICE_PLAYER, state_class=SensorStateClass.MEASUREMENT, icon="mdi:cloud"),
    Cs2HaSensorDescription(key="round_kills", translation_key="round_kills", device_group=DEVICE_PLAYER, state_class=SensorStateClass.MEASUREMENT, icon="mdi:skull"),
    Cs2HaSensorDescription(key="round_headshots", translation_key="round_headshots", device_group=DEVICE_PLAYER, state_class=SensorStateClass.MEASUREMENT, icon="mdi:target"),
    Cs2HaSensorDescription(key="match_kills", translation_key="match_kills", device_group=DEVICE_PLAYER, state_class=SensorStateClass.MEASUREMENT, icon="mdi:skull-crossbones"),
    Cs2HaSensorDescription(key="match_deaths", translation_key="match_deaths", device_group=DEVICE_PLAYER, state_class=SensorStateClass.MEASUREMENT, icon="mdi:grave-stone"),
    Cs2HaSensorDescription(key="match_mvps", translation_key="match_mvps", device_group=DEVICE_PLAYER, state_class=SensorStateClass.MEASUREMENT, icon="mdi:star"),
    Cs2HaSensorDescription(key="active_weapon_display", translation_key="active_weapon_display", device_group=DEVICE_PLAYER, icon="mdi:pistol"),
    Cs2HaSensorDescription(key="active_weapon_ammo_clip", translation_key="active_weapon_ammo_clip", device_group=DEVICE_PLAYER, state_class=SensorStateClass.MEASUREMENT, icon="mdi:ammunition"),
    Cs2HaSensorDescription(key="active_weapon_ammo_reserve", translation_key="active_weapon_ammo_reserve", device_group=DEVICE_PLAYER, state_class=SensorStateClass.MEASUREMENT, icon="mdi:ammunition"),
    Cs2HaSensorDescription(key="bomb_state", translation_key="bomb_state", icon="mdi:bomb"),
    Cs2HaSensorDescription(key="bomb_timer_seconds", translation_key="bomb_timer_seconds", native_unit_of_measurement=UnitOfTime.SECONDS, state_class=SensorStateClass.MEASUREMENT, icon="mdi:timer-outline"),
    Cs2HaSensorDescription(key="bomb_ends_at", translation_key="bomb_ends_at", device_class=SensorDeviceClass.TIMESTAMP, icon="mdi:clock-end"),
    Cs2HaSensorDescription(key="bomb_site", translation_key="bomb_site", icon="mdi:map-marker-radius"),
    Cs2HaSensorDescription(key="last_bomb_event", translation_key="last_bomb_event", entity_category=EntityCategory.DIAGNOSTIC, icon="mdi:history"),
    Cs2HaSensorDescription(key="spectated_player_name", translation_key="spectated_player_name", device_group=DEVICE_SPECTATED, icon="mdi:account"),
    Cs2HaSensorDescription(key="spectated_player_team", translation_key="spectated_player_team", device_group=DEVICE_SPECTATED, icon="mdi:account-group"),
    Cs2HaSensorDescription(key="spectated_health", translation_key="spectated_health", device_group=DEVICE_SPECTATED, state_class=SensorStateClass.MEASUREMENT, icon="mdi:heart"),
    Cs2HaSensorDescription(key="spectated_armor", translation_key="spectated_armor", device_group=DEVICE_SPECTATED, state_class=SensorStateClass.MEASUREMENT, icon="mdi:shield"),
    Cs2HaSensorDescription(key="spectated_money", translation_key="spectated_money", device_group=DEVICE_SPECTATED, state_class=SensorStateClass.MEASUREMENT, icon="mdi:cash"),
    Cs2HaSensorDescription(key="spectated_active_weapon_display", translation_key="spectated_active_weapon_display", device_group=DEVICE_SPECTATED, icon="mdi:pistol"),
    Cs2HaSensorDescription(key="spectated_active_weapon_ammo_clip", translation_key="spectated_active_weapon_ammo_clip", device_group=DEVICE_SPECTATED, state_class=SensorStateClass.MEASUREMENT, icon="mdi:ammunition"),
]


BINARY_SENSOR_DESCRIPTIONS = [
    Cs2HaBinarySensorDescription(key="provider_available", translation_key="provider_available", entity_category=EntityCategory.DIAGNOSTIC, icon="mdi:api"),
    Cs2HaBinarySensorDescription(key="map_available", translation_key="map_available", entity_category=EntityCategory.DIAGNOSTIC, icon="mdi:api"),
    Cs2HaBinarySensorDescription(key="round_available", translation_key="round_available", entity_category=EntityCategory.DIAGNOSTIC, icon="mdi:api"),
    Cs2HaBinarySensorDescription(key="player_available", translation_key="player_available", entity_category=EntityCategory.DIAGNOSTIC, icon="mdi:api"),
    Cs2HaBinarySensorDescription(key="phase_countdowns_available", translation_key="phase_countdowns_available", entity_category=EntityCategory.DIAGNOSTIC, icon="mdi:api"),
    Cs2HaBinarySensorDescription(key="bomb_block_available", translation_key="bomb_block_available", entity_category=EntityCategory.DIAGNOSTIC, icon="mdi:api"),
    Cs2HaBinarySensorDescription(key="allplayers_available", translation_key="allplayers_available", entity_category=EntityCategory.DIAGNOSTIC, icon="mdi:api"),
    Cs2HaBinarySensorDescription(key="allgrenades_available", translation_key="allgrenades_available", entity_category=EntityCategory.DIAGNOSTIC, icon="mdi:api"),
    Cs2HaBinarySensorDescription(key="phase_timer_available", translation_key="phase_timer_available", entity_category=EntityCategory.DIAGNOSTIC, icon="mdi:api"),
    Cs2HaBinarySensorDescription(key="bomb_timer_available", translation_key="bomb_timer_available", entity_category=EntityCategory.DIAGNOSTIC, icon="mdi:api"),
    Cs2HaBinarySensorDescription(key="alive", translation_key="alive", device_group=DEVICE_PLAYER, icon="mdi:heart-pulse"),
    Cs2HaBinarySensorDescription(key="low_health", translation_key="low_health", device_group=DEVICE_PLAYER, icon="mdi:heart-broken"),
    Cs2HaBinarySensorDescription(key="low_ammo", translation_key="low_ammo", device_group=DEVICE_PLAYER, icon="mdi:ammunition"),
    Cs2HaBinarySensorDescription(key="flashed", translation_key="flashed", device_group=DEVICE_PLAYER, icon="mdi:flash"),
    Cs2HaBinarySensorDescription(key="burning", translation_key="burning", device_group=DEVICE_PLAYER, icon="mdi:fire"),
    Cs2HaBinarySensorDescription(key="smoked", translation_key="smoked", device_group=DEVICE_PLAYER, icon="mdi:cloud"),
    Cs2HaBinarySensorDescription(key="has_bomb", translation_key="has_bomb", device_group=DEVICE_PLAYER, icon="mdi:bomb"),
    Cs2HaBinarySensorDescription(key="bomb_planted", translation_key="bomb_planted", icon="mdi:bomb"),
    Cs2HaBinarySensorDescription(key="spectated_player", translation_key="spectated_player", device_group=DEVICE_SPECTATED, entity_category=EntityCategory.DIAGNOSTIC, icon="mdi:eye"),
    Cs2HaBinarySensorDescription(key="using_spectated_player_data", translation_key="using_spectated_player_data", device_group=DEVICE_SPECTATED, entity_category=EntityCategory.DIAGNOSTIC, icon="mdi:swap-horizontal"),
    Cs2HaBinarySensorDescription(key="ignored_spectated_player", translation_key="ignored_spectated_player", device_group=DEVICE_SPECTATED, entity_category=EntityCategory.DIAGNOSTIC, icon="mdi:eye-off"),
    Cs2HaBinarySensorDescription(key="player_data_stale", translation_key="player_data_stale", device_group=DEVICE_SPECTATED, entity_category=EntityCategory.DIAGNOSTIC, icon="mdi:clock-alert"),
    Cs2HaBinarySensorDescription(key="spectated_player_data_available", translation_key="spectated_player_data_available", device_group=DEVICE_SPECTATED, entity_category=EntityCategory.DIAGNOSTIC, icon="mdi:database-check"),
    Cs2HaBinarySensorDescription(key="spectated_alive", translation_key="spectated_alive", device_group=DEVICE_SPECTATED, icon="mdi:heart-pulse"),
    Cs2HaBinarySensorDescription(key="spectated_low_health", translation_key="spectated_low_health", device_group=DEVICE_SPECTATED, icon="mdi:heart-broken"),
    Cs2HaBinarySensorDescription(key="spectated_low_ammo", translation_key="spectated_low_ammo", device_group=DEVICE_SPECTATED, icon="mdi:ammunition"),
]

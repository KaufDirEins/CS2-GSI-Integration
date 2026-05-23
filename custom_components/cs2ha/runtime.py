from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any

from .const import (
    CONF_GSI_TOKEN,
    CONF_LOW_AMMO_THRESHOLD,
    CONF_LOW_HEALTH_THRESHOLD,
    CONF_USE_SPECTATED_PLAYER_DATA,
    CONF_ESTIMATE_TIMERS,
    DEFAULT_LOW_AMMO_THRESHOLD,
    DEFAULT_LOW_HEALTH_THRESHOLD,
    DEFAULT_ESTIMATE_TIMERS,
)
from .core.derived import DerivedInput, build_derived_state
from .core.events import detect_events
from .core.state import get_own_player_snapshot, get_steam_id, merge_full_state, received_block_names
from .core.token import validate_gsi_token


@dataclass(slots=True)
class Cs2HaRuntime:
    entry_id: str
    options: dict[str, Any]
    state: dict[str, Any] = field(default_factory=dict)
    derived_state: dict[str, Any] = field(default_factory=dict)
    events: list[dict[str, Any]] = field(default_factory=list)
    steam_id: str = "unknown"
    payload_counter: int = 0
    last_bomb_event: str = "none"
    last_own_player: dict[str, Any] | None = None
    bomb_planted_at: datetime | None = None
    phase_started_at: datetime | None = None
    last_known_phase: str | None = None
    listeners: list[Callable[[], None]] = field(default_factory=list)

    def add_listener(self, listener: Callable[[], None]) -> Callable[[], None]:
        self.listeners.append(listener)

        def remove_listener() -> None:
            if listener in self.listeners:
                self.listeners.remove(listener)

        return remove_listener

    def set_use_spectated_player_data(self, value: bool) -> None:
        self.options[CONF_USE_SPECTATED_PLAYER_DATA] = value
        self._rebuild_derived_state()
        self._notify_listeners()

    def handle_payload(self, payload: dict[str, Any]) -> tuple[bool, str, list[dict[str, Any]]]:
        expected_token = self.options.get(CONF_GSI_TOKEN, "")
        if not validate_gsi_token(payload, expected_token):
            return False, "unauthorized", []

        steam_id = get_steam_id(payload)
        if not steam_id:
            return False, "missing_steam_id", []

        previous_state = self.state
        previous_derived_state = self.derived_state
        current_blocks = received_block_names(payload)
        full_state = merge_full_state(previous_state, payload)
        
        current_time = datetime.now(timezone.utc)
        
        # Track bomb planted time
        bomb = full_state.get("bomb") or {}
        bomb_state = bomb.get("state")
        if bomb_state == "planted" and self.last_bomb_event != "planted":
            self.bomb_planted_at = current_time
        elif bomb_state not in {"planted", "defusing"}:
            self.bomb_planted_at = None

        # Track phase started time
        round_data = full_state.get("round") or {}
        current_phase = round_data.get("phase")
        if current_phase and current_phase != self.last_known_phase:
            self.phase_started_at = current_time
            self.last_known_phase = current_phase

        self.steam_id = steam_id
        self.state = full_state
        self.payload_counter += 1
        result = build_derived_state(
            DerivedInput(
                steam_id=steam_id,
                state=full_state,
                current_blocks=current_blocks,
                payload_counter=self.payload_counter,
                previous_state=previous_state,
                last_own_player=self.last_own_player,
                last_bomb_event=self.last_bomb_event,
                use_spectated_player_data=self.options.get(CONF_USE_SPECTATED_PLAYER_DATA, True),
                low_health_threshold=self.options.get(
                    CONF_LOW_HEALTH_THRESHOLD,
                    DEFAULT_LOW_HEALTH_THRESHOLD,
                ),
                low_ammo_threshold=self.options.get(
                    CONF_LOW_AMMO_THRESHOLD,
                    DEFAULT_LOW_AMMO_THRESHOLD,
                ),
                estimate_timers=self.options.get(
                    CONF_ESTIMATE_TIMERS,
                    DEFAULT_ESTIMATE_TIMERS,
                ),
                bomb_planted_at=self.bomb_planted_at,
                phase_started_at=self.phase_started_at,
            ),
        )

        self.derived_state = result.derived_state
        self.last_bomb_event = result.last_bomb_event
        self.last_own_player = result.own_player_snapshot or get_own_player_snapshot(steam_id, full_state) or self.last_own_player
        self.events = detect_events(previous_state, full_state, previous_derived_state, self.derived_state)
        self._notify_listeners()

        return True, "ok", self.events

    def _rebuild_derived_state(self) -> None:
        if not self.state:
            return

        result = build_derived_state(
            DerivedInput(
                steam_id=self.steam_id,
                state=self.state,
                current_blocks=set(),
                payload_counter=self.payload_counter,
                last_own_player=self.last_own_player,
                last_bomb_event=self.last_bomb_event,
                use_spectated_player_data=self.options.get(CONF_USE_SPECTATED_PLAYER_DATA, True),
                low_health_threshold=self.options.get(CONF_LOW_HEALTH_THRESHOLD, DEFAULT_LOW_HEALTH_THRESHOLD),
                low_ammo_threshold=self.options.get(CONF_LOW_AMMO_THRESHOLD, DEFAULT_LOW_AMMO_THRESHOLD),
                estimate_timers=self.options.get(CONF_ESTIMATE_TIMERS, DEFAULT_ESTIMATE_TIMERS),
                bomb_planted_at=self.bomb_planted_at,
                phase_started_at=self.phase_started_at,
            ),
        )
        self.derived_state = result.derived_state
        self.last_bomb_event = result.last_bomb_event

    def _notify_listeners(self) -> None:
        for listener in list(self.listeners):
            listener()

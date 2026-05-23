from __future__ import annotations


def detect_events(
    previous_state: dict | None,
    state: dict,
    previous_derived_state: dict | None,
    derived_state: dict,
) -> list[dict]:
    if not previous_state or not previous_derived_state:
        return []

    events = []
    _add_basic_change_events(events, previous_state, state, previous_derived_state, derived_state)
    _add_round_events(events, previous_state, state)
    _add_bomb_events(events, previous_state, state)
    _add_player_events(events, previous_derived_state, derived_state)
    _add_grenade_events(events, previous_state, state)

    return events


def _add_basic_change_events(events: list[dict], previous_state: dict, state: dict, previous_derived: dict, derived: dict) -> None:
    _add_changed_event(events, "map_changed", (previous_state.get("map") or {}).get("name"), (state.get("map") or {}).get("name"))
    _add_changed_event(events, "score_changed", previous_derived.get("scoreline"), derived.get("scoreline"))
    _add_changed_event(
        events,
        "weapon_changed",
        previous_derived.get("active_weapon"),
        derived.get("active_weapon"),
        {"display": derived.get("active_weapon_display")},
    )
    _add_changed_event(
        events,
        "spectated_player_changed",
        previous_derived.get("reported_player_steamid"),
        derived.get("reported_player_steamid"),
        {"name": derived.get("reported_player_name")},
    )


def _add_round_events(events: list[dict], previous_state: dict, state: dict) -> None:
    previous_round = previous_state.get("round") or {}
    current_round = state.get("round") or {}

    if previous_round.get("phase") == current_round.get("phase"):
        return

    if current_round.get("phase") == "freezetime":
        events.append(_create_event("round_freezetime", previous_round.get("phase"), current_round.get("phase")))

    if current_round.get("phase") == "live":
        events.append(_create_event("round_live", previous_round.get("phase"), current_round.get("phase")))
        events.append(_create_event("round_started", previous_round.get("phase"), current_round.get("phase")))

    if current_round.get("phase") == "over":
        events.append(_create_event("round_over", previous_round.get("phase"), current_round.get("phase")))

    if previous_round.get("win_team") != current_round.get("win_team") and current_round.get("win_team"):
        winner = str(current_round["win_team"]).lower()
        event_type = "round_won_ct" if winner == "ct" else "round_won_t"
        events.append(_create_event(event_type, previous_round.get("win_team"), current_round.get("win_team")))


def _add_bomb_events(events: list[dict], previous_state: dict, state: dict) -> None:
    previous_bomb_state = (previous_state.get("bomb") or {}).get("state") or (previous_state.get("round") or {}).get("bomb") or "inactive"
    current_bomb_state = (state.get("bomb") or {}).get("state") or (state.get("round") or {}).get("bomb") or "inactive"

    if previous_bomb_state == current_bomb_state:
        return

    event_type = {
        "planted": "bomb_planted",
        "defusing": "bomb_defusing",
        "defused": "bomb_defused",
        "exploded": "bomb_exploded",
        "dropped": "bomb_dropped",
        "carried": "bomb_carried",
    }.get(current_bomb_state)

    if event_type:
        events.append(_create_event(event_type, previous_bomb_state, current_bomb_state))


def _add_player_events(events: list[dict], previous_derived: dict, derived: dict) -> None:
    previous_health = int(previous_derived.get("health") or 0)
    current_health = int(derived.get("health") or 0)

    if previous_health > 0 and current_health <= 0:
        events.append(_create_event("player_died", previous_health, current_health))

    if previous_health <= 0 < current_health:
        events.append(_create_event("player_respawned", previous_health, current_health))

    if previous_derived.get("low_health") != "ON" and derived.get("low_health") == "ON":
        events.append(_create_event("low_health", previous_health, current_health))

    if previous_derived.get("low_ammo") != "ON" and derived.get("low_ammo") == "ON":
        events.append(
            _create_event(
                "ammo_low",
                previous_derived.get("active_weapon_ammo_clip"),
                derived.get("active_weapon_ammo_clip"),
                {"weapon": derived.get("active_weapon_display")},
            ),
        )

    if _is_new_clutch(previous_derived.get("clutch_state"), derived.get("clutch_state")):
        events.append(_create_event("clutch_started", previous_derived.get("clutch_state"), derived.get("clutch_state")))


def _add_grenade_events(events: list[dict], previous_state: dict, state: dict) -> None:
    previous_grenades = previous_state.get("allgrenades") or {}
    current_grenades = state.get("allgrenades") or {}
    previous_ids = set(previous_grenades)
    current_ids = set(current_grenades)

    for grenade_id in current_ids - previous_ids:
        events.append(_create_event("grenade_created", "missing", grenade_id, current_grenades[grenade_id]))

    for grenade_id in previous_ids - current_ids:
        events.append(_create_event("grenade_removed", grenade_id, "missing", previous_grenades[grenade_id]))


def _add_changed_event(events: list[dict], event_type: str, previous, current, details: dict | None = None) -> None:
    if previous is None or current is None or previous == current:
        return

    events.append(_create_event(event_type, previous, current, details or {}))


def _is_new_clutch(previous_clutch_state, current_clutch_state) -> bool:
    previous_text = str(previous_clutch_state or "")
    current_text = str(current_clutch_state or "")
    return not previous_text.startswith("1v") and current_text.startswith("1v")


def _create_event(event_type: str, previous, current, details: dict | None = None) -> dict:
    return {
        "type": event_type,
        "previous": previous,
        "current": current,
        "details": details or {},
    }


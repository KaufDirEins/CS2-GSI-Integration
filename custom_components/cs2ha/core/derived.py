from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from typing import Any

from .grenades import summarize_all_grenades
from .numbers import byte_to_percent, on_off, parse_number, round_number
from .state import get_player_steam_id
from .teams import get_clutch_state, summarize_teams
from .weapons import summarize_weapons


@dataclass(slots=True)
class DerivedInput:
    steam_id: str
    state: dict[str, Any]
    current_blocks: set[str]
    payload_counter: int
    previous_state: dict[str, Any] | None = None
    last_own_player: dict[str, Any] | None = None
    last_bomb_event: str = "none"
    use_spectated_player_data: bool = True
    low_health_threshold: int = 30
    low_ammo_threshold: int = 5
    estimate_timers: bool = False
    bomb_planted_at: datetime | None = None
    phase_started_at: datetime | None = None


@dataclass(slots=True)
class DerivedResult:
    derived_state: dict[str, Any]
    last_bomb_event: str
    own_player_snapshot: dict[str, Any] | None


def build_derived_state(input_data: DerivedInput) -> DerivedResult:
    context = _build_context(input_data)
    next_last_bomb_event = _get_next_last_bomb_event(context)

    derived_state = {}
    derived_state.update(_build_update_diagnostics(context))
    derived_state.update(_build_availability_diagnostics(context))
    derived_state.update(_build_spectator_diagnostics(context))
    derived_state.update(_build_map_values(context))
    derived_state.update(_build_player_values(context, "", context["player"], context["player_state"], context["match_stats"]))
    derived_state.update(_build_weapon_values(context, "", context["player"]))
    derived_state.update(
        _build_player_values(
            context,
            "spectated_",
            context["spectated_player"],
            context["spectated_player_state"],
            context["spectated_match_stats"],
        ),
    )
    derived_state.update(_build_weapon_values(context, "spectated_", context["spectated_player"]))
    derived_state.update(_build_bomb_values(context, next_last_bomb_event))
    derived_state.update(_build_team_values(context))
    derived_state.update(_build_live_grenade_values(context))

    return DerivedResult(
        derived_state=derived_state,
        last_bomb_event=next_last_bomb_event,
        own_player_snapshot=_get_own_player_snapshot_from_context(context),
    )


def _build_context(input_data: DerivedInput) -> dict[str, Any]:
    state = input_data.state
    reported_player = state.get("player") or {}
    current_date = datetime.now(timezone.utc)
    provider = state.get("provider") if isinstance(state.get("provider"), dict) else {}
    provider_steam_id = provider.get("steamid") or input_data.steam_id
    reported_player_steam_id = get_player_steam_id(reported_player)
    is_spectated_player = bool(
        provider_steam_id and reported_player_steam_id and str(provider_steam_id) != reported_player_steam_id,
    )

    player_selection = _select_own_player_data(
        reported_player,
        is_spectated_player,
        input_data.last_own_player,
    )
    spectated_player_selection = _select_spectated_player_data(
        reported_player,
        is_spectated_player,
        input_data.use_spectated_player_data,
    )
    player = player_selection["player"]
    spectated_player = spectated_player_selection["player"]

    return {
        "input": input_data,
        "state": state,
        "reported_player": reported_player,
        "current_date": current_date,
        "provider_steam_id": provider_steam_id,
        "reported_player_steam_id": reported_player_steam_id,
        "is_spectated_player": is_spectated_player,
        "player_selection": player_selection,
        "spectated_player_selection": spectated_player_selection,
        "player": player,
        "spectated_player": spectated_player,
        "player_state": player.get("state") or {},
        "spectated_player_state": spectated_player.get("state") or {},
        "match_stats": player.get("match_stats") or {},
        "spectated_match_stats": spectated_player.get("match_stats") or {},
        "round": state.get("round") or {},
        "map": state.get("map") or {},
        "phase": state.get("phase_countdowns") or {},
        "all_players": state.get("allplayers") or {},
        "current_blocks": input_data.current_blocks,
    }


def _select_own_player_data(reported_player: dict, is_spectated_player: bool, last_own_player: dict | None) -> dict:
    if not reported_player:
        return {"player": {}, "source": "none", "stale": False}

    if not is_spectated_player:
        return {"player": reported_player, "source": "own", "stale": False}

    if last_own_player:
        return {"player": last_own_player, "source": "last_own", "stale": True}

    return {"player": {}, "source": "none", "stale": True}


def _select_spectated_player_data(
    reported_player: dict,
    is_spectated_player: bool,
    use_spectated_player_data: bool,
) -> dict:
    if not is_spectated_player:
        return {"player": {}, "source": "none", "stale": False}

    if not use_spectated_player_data:
        return {"player": {}, "source": "disabled", "stale": False}

    return {"player": reported_player, "source": "spectated", "stale": False}


def _build_update_diagnostics(context: dict) -> dict:
    input_data = context["input"]
    state = context["state"]
    current_block_names = [block for block in context["current_blocks"] if block != "auth"]
    known_block_names = [block for block in state if block != "auth"]

    return {
        "last_update": context["current_date"].isoformat(),
        "payload_counter": input_data.payload_counter,
        "blocks_seen": ", ".join(current_block_names) or "none",
        "known_blocks": ", ".join(known_block_names) or "none",
        "block_count": len(current_block_names),
        "known_block_count": len(known_block_names),
    }


def _build_availability_diagnostics(context: dict) -> dict:
    blocks = context["current_blocks"]
    reported_player = context["reported_player"]

    return {
        "provider_available": on_off("provider" in blocks),
        "map_available": on_off("map" in blocks),
        "round_available": on_off("round" in blocks),
        "player_available": on_off("player" in blocks),
        "player_state_available": on_off("player" in blocks and "state" in reported_player),
        "player_weapons_available": on_off("player" in blocks and "weapons" in reported_player),
        "player_position_available": on_off("player" in blocks and "position" in reported_player),
        "phase_countdowns_available": on_off("phase_countdowns" in blocks),
        "bomb_block_available": on_off("bomb" in blocks),
        "allplayers_available": on_off("allplayers" in blocks),
        "allgrenades_available": on_off("allgrenades" in blocks),
    }


def _build_spectator_diagnostics(context: dict) -> dict:
    reported_player = context["reported_player"]
    spectated_selection = context["spectated_player_selection"]
    player_selection = context["player_selection"]

    return {
        "provider_steamid": context["provider_steam_id"] or "unknown",
        "reported_player_steamid": context["reported_player_steam_id"] or "unknown",
        "reported_player_name": reported_player.get("name") or "unknown",
        "reported_player_team": reported_player.get("team") or "unknown",
        "spectated_player": on_off(context["is_spectated_player"]),
        "use_spectated_player_data": on_off(context["input"].use_spectated_player_data),
        "using_spectated_player_data": on_off(spectated_selection["source"] == "spectated"),
        "ignored_spectated_player": on_off(
            context["is_spectated_player"] and not context["input"].use_spectated_player_data,
        ),
        "player_data_stale": on_off(player_selection["stale"]),
        "player_data_source": player_selection["source"],
        "spectated_player_data_available": on_off(spectated_selection["source"] == "spectated"),
        "spectated_player_data_source": spectated_selection["source"],
    }


def _build_map_values(context: dict) -> dict:
    map_data = context["map"]
    round_data = context["round"]
    phase = context["phase"]
    ct_score = parse_number((map_data.get("team_ct") or {}).get("score")) or 0
    t_score = parse_number((map_data.get("team_t") or {}).get("score")) or 0
    phase_countdown_seconds = _get_phase_countdown_seconds(context)

    return {
        "map_name": map_data.get("name") or "unknown",
        "map_mode": map_data.get("mode") or "unknown",
        "map_phase": map_data.get("phase") or "unknown",
        "map_round": parse_number(map_data.get("round")) or 0,
        "map_round_wins": str(map_data.get("round_wins") or {}),
        "round_phase": round_data.get("phase") or "unknown",
        "round_win_team": round_data.get("win_team") or "none",
        "phase": phase.get("phase") or round_data.get("phase") or map_data.get("phase") or "unknown",
        "phase_ends_in_seconds": phase_countdown_seconds or 0,
        "phase_ends_at": _get_timer_ends_at(context, phase_countdown_seconds),
        "phase_timer_available": on_off(_is_positive_number(phase_countdown_seconds)),
        "timer_source": _get_timer_source(context, phase_countdown_seconds),
        "ct_score": ct_score,
        "t_score": t_score,
        "ct_name": (map_data.get("team_ct") or {}).get("name") or "CT",
        "t_name": (map_data.get("team_t") or {}).get("name") or "T",
        "ct_timeouts_remaining": parse_number((map_data.get("team_ct") or {}).get("timeouts_remaining")) or 0,
        "t_timeouts_remaining": parse_number((map_data.get("team_t") or {}).get("timeouts_remaining")) or 0,
        "scoreline": f"CT {ct_score} - {t_score} T",
    }


def _build_player_values(context: dict, prefix: str, player: dict, player_state: dict, match_stats: dict) -> dict:
    health = parse_number(player_state.get("health")) or 0
    kills = parse_number(match_stats.get("kills")) or 0
    deaths = parse_number(match_stats.get("deaths")) or 0
    round_kills = parse_number(player_state.get("round_kills")) or 0
    round_headshots = parse_number(player_state.get("round_killhs")) or 0
    low_health_threshold = context["input"].low_health_threshold

    values = {
        "player_name": player.get("name") or "unknown",
        "player_steamid": get_player_steam_id(player) or "unknown",
        "player_team": player.get("team") or "unknown",
        "player_activity": player.get("activity") or "unknown",
        "player_observer_slot": parse_number(player.get("observer_slot")) or 0,
        "player_spectarget": player.get("spectarget") or "unknown",
        "player_position": player.get("position") or "unknown",
        "player_forward": player.get("forward") or "unknown",
        "health": health,
        "armor": parse_number(player_state.get("armor")) or 0,
        "money": parse_number(player_state.get("money")) or 0,
        "equipment_value": parse_number(player_state.get("equip_value")) or 0,
        "alive": on_off(health > 0),
        "low_health": on_off(0 < health <= low_health_threshold),
        "has_helmet": on_off(bool(player_state.get("helmet"))),
        "flashed": on_off((parse_number(player_state.get("flashed")) or 0) > 0),
        "flashed_percent": byte_to_percent(player_state.get("flashed")),
        "burning": on_off((parse_number(player_state.get("burning")) or 0) > 0),
        "burning_percent": byte_to_percent(player_state.get("burning")),
        "smoked": on_off((parse_number(player_state.get("smoked")) or 0) > 0),
        "smoked_percent": byte_to_percent(player_state.get("smoked")),
        "round_kills": round_kills,
        "round_headshots": round_headshots,
        "round_headshot_rate": _get_percentage(round_headshots, round_kills),
        "match_kills": kills,
        "match_assists": parse_number(match_stats.get("assists")) or 0,
        "match_deaths": deaths,
        "match_score": parse_number(match_stats.get("score")) or 0,
        "match_mvps": parse_number(match_stats.get("mvps")) or 0,
        "kill_death_ratio": round_number(kills / deaths, 2) if deaths > 0 else kills,
        "kill_death_diff": kills - deaths,
    }

    return _prefix_keys(values, prefix)


def _build_weapon_values(context: dict, prefix: str, player: dict) -> dict:
    weapons = summarize_weapons(player.get("weapons"))
    low_ammo_threshold = context["input"].low_ammo_threshold

    values = {
        "active_weapon": weapons["active_name"],
        "active_weapon_display": weapons["active_display_name"],
        "active_weapon_type": weapons["active_type"],
        "active_weapon_ammo_clip": weapons["active_ammo_clip"] or 0,
        "active_weapon_ammo_reserve": weapons["active_ammo_reserve"] or 0,
        "low_ammo": on_off(0 < (weapons["active_ammo_clip"] or 0) <= low_ammo_threshold),
        "primary_weapon": weapons["primary_display_name"],
        "secondary_weapon": weapons["secondary_display_name"],
        "grenades_total": weapons["grenades_total"],
        "flashbangs": weapons["flashbangs"],
        "smoke_grenades": weapons["smoke_grenades"],
        "he_grenades": weapons["he_grenades"],
        "fire_grenades": weapons["fire_grenades"],
        "decoy_grenades": weapons["decoy_grenades"],
        "has_bomb": on_off(weapons["has_bomb"]),
        "has_defuse_kit": on_off(weapons["has_defuse_kit"]),
    }

    return _prefix_keys(values, prefix)


def _build_bomb_values(context: dict, last_bomb_event: str) -> dict:
    normalized_bomb_state = _normalize_bomb_state(context)
    bomb_timer_seconds = _get_bomb_timer_seconds(context)
    state = context["state"]
    bomb = state.get("bomb") or {}

    return {
        "bomb_state": normalized_bomb_state,
        "bomb_planted": on_off(normalized_bomb_state in {"planted", "defusing"}),
        "bomb_timer_seconds": bomb_timer_seconds,
        "bomb_ends_at": _get_timer_ends_at(context, bomb_timer_seconds),
        "bomb_timer_available": on_off(_is_positive_number(bomb_timer_seconds)),
        "bomb_site": bomb.get("site") or "unknown",
        "bomb_position": bomb.get("position") or "unknown",
        "bomb_carrier": bomb.get("player") or bomb.get("player_steamid") or "unknown",
        "last_bomb_event": last_bomb_event,
    }


def _build_team_values(context: dict) -> dict:
    teams = summarize_teams(context["all_players"])
    if not teams:
        return {
            "ct_alive": None,
            "t_alive": None,
            "ct_players": None,
            "t_players": None,
            "ct_health_total": None,
            "t_health_total": None,
            "ct_equipment_value": None,
            "t_equipment_value": None,
            "alive_total": None,
            "alive_advantage": None,
            "clutch_state": None,
        }

    player_team = context["player"].get("team")
    return {
        "ct_alive": teams["CT"]["alive"],
        "t_alive": teams["T"]["alive"],
        "ct_players": teams["CT"]["players"],
        "t_players": teams["T"]["players"],
        "ct_health_total": teams["CT"]["health"],
        "t_health_total": teams["T"]["health"],
        "ct_equipment_value": teams["CT"]["equipment_value"],
        "t_equipment_value": teams["T"]["equipment_value"],
        "alive_total": teams["CT"]["alive"] + teams["T"]["alive"],
        "alive_advantage": teams["CT"]["alive"] - teams["T"]["alive"],
        "clutch_state": get_clutch_state(player_team, teams),
    }


def _build_live_grenade_values(context: dict) -> dict:
    grenades = summarize_all_grenades(context["state"].get("allgrenades"))
    if not grenades:
        return {
            "live_grenades_total": None,
            "live_smokes": None,
            "live_fires": None,
            "live_flashbangs": None,
            "live_he_grenades": None,
        }

    return {
        "live_grenades_total": grenades["total"],
        "live_smokes": grenades["smokes"],
        "live_fires": grenades["fires"],
        "live_flashbangs": grenades["flashbangs"],
        "live_he_grenades": grenades["he_grenades"],
    }


def _get_next_last_bomb_event(context: dict) -> str:
    normalized_state = _normalize_bomb_state(context)
    previous_state = context["input"].previous_state
    previous_normalized = None

    if previous_state:
        previous_context = {
            "state": previous_state,
            "round": previous_state.get("round") or {},
        }
        previous_normalized = _normalize_bomb_state(previous_context)

    if previous_normalized != normalized_state and normalized_state and normalized_state != "inactive":
        return normalized_state

    return context["input"].last_bomb_event or "none"


def _normalize_bomb_state(context: dict) -> str:
    state = context["state"]
    round_data = context.get("round") or state.get("round") or {}
    bomb = state.get("bomb") or {}
    raw_bomb_state = bomb.get("state")
    round_bomb = round_data.get("bomb")
    round_phase = round_data.get("phase")

    if round_phase == "over":
        if round_bomb in {"exploded", "defused"}:
            return round_bomb
        if raw_bomb_state in {"planted", "defusing", "planting"}:
            return "inactive"

    if round_phase == "freezetime":
        return "inactive"

    return raw_bomb_state or round_bomb or "inactive"


def _get_bomb_timer_seconds(context: dict) -> float | int:
    normalized_state = _normalize_bomb_state(context)
    if normalized_state not in {"planted", "defusing"}:
        return 0

    phase = context["phase"]
    if phase.get("phase") not in {"bomb", "defuse"}:
        return 0

    countdown = _get_phase_countdown_seconds(context)
    if _is_positive_number(countdown):
        return countdown

    input_data = context["input"]
    if input_data.estimate_timers and input_data.bomb_planted_at:
        elapsed = (context["current_date"] - input_data.bomb_planted_at).total_seconds()
        return max(0.0, 40.0 - elapsed)

    return 0


def _get_phase_countdown_seconds(context: dict) -> float | int | None:
    if "phase_countdowns" in context["current_blocks"]:
        return parse_number(context["phase"].get("phase_ends_in"))
        
    input_data = context["input"]
    if input_data.estimate_timers and input_data.phase_started_at:
        elapsed = (context["current_date"] - input_data.phase_started_at).total_seconds()
        round_phase = context["round"].get("phase")
        if round_phase == "live":
            return max(0.0, 115.0 - elapsed)
        if round_phase == "freezetime":
            return max(0.0, 15.0 - elapsed)

    return None


def _get_timer_source(context: dict, phase_countdown_seconds: float | int | None) -> str:
    if not _is_positive_number(phase_countdown_seconds):
        return "unavailable"
    if "phase_countdowns" in context["current_blocks"]:
        return "phase_countdowns"
    return "estimated"


def _get_timer_ends_at(context: dict, seconds: float | int | None) -> str:
    if not _is_positive_number(seconds):
        return "None"

    return (context["current_date"] + timedelta(seconds=float(seconds))).isoformat()


def _is_positive_number(value: float | int | None) -> bool:
    return value is not None and value > 0


def _get_percentage(value: float | int, total: float | int) -> float:
    if total <= 0:
        return 0

    return round_number((value / total) * 100, 1)


def _prefix_keys(values: dict, prefix: str) -> dict:
    if not prefix:
        return values

    return {f"{prefix}{key}": value for key, value in values.items()}


def _get_own_player_snapshot_from_context(context: dict) -> dict | None:
    if context["player_selection"]["source"] != "own":
        return None

    return context["player"]

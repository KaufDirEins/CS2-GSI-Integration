from __future__ import annotations

from copy import deepcopy

from .official import META_BLOCKS


def get_steam_id(payload: dict) -> str | None:
    provider = payload.get("provider")
    if isinstance(provider, dict) and provider.get("steamid"):
        return str(provider["steamid"])

    player = payload.get("player")
    if isinstance(player, dict):
        steam_id = get_player_steam_id(player)
        if steam_id:
            return steam_id

    return None


def get_player_steam_id(player: dict | None) -> str | None:
    if not isinstance(player, dict):
        return None

    if player.get("steamid"):
        return str(player["steamid"])

    if player.get("xuid"):
        return str(player["xuid"])

    return None


def merge_full_state(previous_state: dict | None, payload: dict) -> dict:
    previous_state = previous_state or {}
    merged = deepcopy(previous_state)

    if _is_round_reset(payload) and "bomb" not in payload:
        merged.pop("bomb", None)

    for key, value in payload.items():
        if key in META_BLOCKS:
            continue

        merged[key] = deepcopy(value)

    return merged


def received_block_names(payload: dict) -> set[str]:
    return {key for key in payload if key not in META_BLOCKS}


def get_own_player_snapshot(steam_id: str, state: dict) -> dict | None:
    player = state.get("player")
    provider = state.get("provider") if isinstance(state.get("provider"), dict) else {}
    provider_steam_id = provider.get("steamid") or steam_id
    player_steam_id = get_player_steam_id(player)

    if not player or not provider_steam_id or not player_steam_id:
        return None

    if str(provider_steam_id) != player_steam_id:
        return None

    return deepcopy(player)


def _is_round_reset(payload: dict) -> bool:
    round_block = payload.get("round")
    if not isinstance(round_block, dict):
        return False

    return round_block.get("phase") == "freezetime"


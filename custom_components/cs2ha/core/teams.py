from __future__ import annotations


def summarize_teams(all_players: dict | None) -> dict | None:
    if not all_players:
        return None

    summary = {
        "CT": _create_empty_team_summary(),
        "T": _create_empty_team_summary(),
        "unknown": _create_empty_team_summary(),
    }

    for player in all_players.values():
        team_key = _get_team_key(player.get("team"))
        team_summary = summary[team_key]
        player_state = player.get("state") or {}
        health = int(player_state.get("health") or 0)

        team_summary["players"] += 1
        team_summary["alive"] += 1 if health > 0 else 0
        team_summary["health"] += health
        team_summary["armor"] += int(player_state.get("armor") or 0)
        team_summary["equipment_value"] += int(player_state.get("equip_value") or 0)

    return summary


def get_clutch_state(player_team: str | None, teams: dict) -> str:
    if player_team not in {"CT", "T"}:
        return "unknown"

    own_alive = teams[player_team]["alive"]
    enemy_team = "T" if player_team == "CT" else "CT"
    enemy_alive = teams[enemy_team]["alive"]

    if own_alive == 0 and enemy_alive == 0:
        return "none"

    return f"{own_alive}v{enemy_alive}"


def _create_empty_team_summary() -> dict:
    return {
        "players": 0,
        "alive": 0,
        "health": 0,
        "armor": 0,
        "equipment_value": 0,
    }


def _get_team_key(team: str | None) -> str:
    if team == "CT":
        return "CT"

    if team == "T":
        return "T"

    return "unknown"


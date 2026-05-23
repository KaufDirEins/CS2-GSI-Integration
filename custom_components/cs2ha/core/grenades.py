from __future__ import annotations

import re


def summarize_all_grenades(all_grenades: dict | None) -> dict | None:
    if not all_grenades:
        return None

    grenade_values = list(all_grenades.values())

    return {
        "total": len(grenade_values),
        "smokes": _count_grenades_matching(grenade_values, "smoke"),
        "fires": _count_grenades_matching(grenade_values, "molotov|incendiary|fire"),
        "flashbangs": _count_grenades_matching(grenade_values, "flash"),
        "he_grenades": _count_grenades_matching(grenade_values, "hegrenade|frag"),
    }


def _count_grenades_matching(grenade_values: list[dict], pattern: str) -> int:
    regex = re.compile(pattern)
    count = 0

    for grenade in grenade_values:
        grenade_type = str(grenade.get("type") or grenade.get("name") or "")
        if regex.search(grenade_type):
            count += 1

    return count


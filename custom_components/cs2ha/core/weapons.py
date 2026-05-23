from __future__ import annotations

from .numbers import parse_number

WEAPON_DISPLAY_NAMES = {
    "weapon_ak47": "AK-47",
    "weapon_aug": "AUG",
    "weapon_awp": "AWP",
    "weapon_bizon": "PP-Bizon",
    "weapon_c4": "C4",
    "weapon_cz75a": "CZ75-Auto",
    "weapon_deagle": "Desert Eagle",
    "weapon_decoy": "Decoy",
    "weapon_elite": "Dual Berettas",
    "weapon_famas": "FAMAS",
    "weapon_fiveseven": "Five-SeveN",
    "weapon_flashbang": "Flashbang",
    "weapon_g3sg1": "G3SG1",
    "weapon_galilar": "Galil AR",
    "weapon_glock": "Glock-18",
    "weapon_hegrenade": "HE Grenade",
    "weapon_hkp2000": "P2000",
    "weapon_incgrenade": "Incendiary",
    "weapon_knife": "Knife",
    "weapon_m4a1": "M4A4",
    "weapon_m4a1_silencer": "M4A1-S",
    "weapon_mac10": "MAC-10",
    "weapon_mag7": "MAG-7",
    "weapon_molotov": "Molotov",
    "weapon_mp5sd": "MP5-SD",
    "weapon_mp7": "MP7",
    "weapon_mp9": "MP9",
    "weapon_negev": "Negev",
    "weapon_nova": "Nova",
    "weapon_p250": "P250",
    "weapon_p90": "P90",
    "weapon_revolver": "R8 Revolver",
    "weapon_sawedoff": "Sawed-Off",
    "weapon_scar20": "SCAR-20",
    "weapon_sg556": "SG 553",
    "weapon_smokegrenade": "Smoke",
    "weapon_ssg08": "SSG 08",
    "weapon_taser": "Zeus x27",
    "weapon_tec9": "Tec-9",
    "weapon_ump45": "UMP-45",
    "weapon_usp_silencer": "USP-S",
    "weapon_xm1014": "XM1014",
}

GRENADE_WEAPON_NAMES = {
    "weapon_flashbang",
    "weapon_smokegrenade",
    "weapon_hegrenade",
    "weapon_molotov",
    "weapon_incgrenade",
    "weapon_decoy",
}


def summarize_weapons(weapons: dict | None) -> dict:
    weapon_values = list((weapons or {}).values())
    active_weapon = _get_active_weapon(weapons)
    primary_weapon = next((weapon for weapon in weapon_values if _is_primary_weapon(weapon)), None)
    secondary_weapon = next((weapon for weapon in weapon_values if _is_secondary_weapon(weapon)), None)
    grenade_counts = _count_grenades(weapon_values)

    return {
        "active_name": active_weapon.get("name", "none") if active_weapon else "none",
        "active_display_name": format_weapon_name(active_weapon.get("name") if active_weapon else None),
        "active_type": active_weapon.get("type", "none") if active_weapon else "none",
        "active_ammo_clip": parse_number(active_weapon.get("ammo_clip")) if active_weapon else 0,
        "active_ammo_reserve": parse_number(active_weapon.get("ammo_reserve")) if active_weapon else 0,
        "primary_display_name": format_weapon_name(primary_weapon.get("name") if primary_weapon else None),
        "secondary_display_name": format_weapon_name(secondary_weapon.get("name") if secondary_weapon else None),
        "grenades_total": grenade_counts["total"],
        "flashbangs": grenade_counts["flashbangs"],
        "smoke_grenades": grenade_counts["smoke_grenades"],
        "he_grenades": grenade_counts["he_grenades"],
        "fire_grenades": grenade_counts["fire_grenades"],
        "decoy_grenades": grenade_counts["decoy_grenades"],
        "has_bomb": any(weapon.get("name") == "weapon_c4" for weapon in weapon_values),
        "has_defuse_kit": any(weapon.get("name") == "weapon_defuser" for weapon in weapon_values),
    }


def format_weapon_name(name: str | None) -> str:
    if not name:
        return "none"

    if name in WEAPON_DISPLAY_NAMES:
        return WEAPON_DISPLAY_NAMES[name]

    return name.removeprefix("weapon_").replace("_", " ").upper()


def _get_active_weapon(weapons: dict | None) -> dict | None:
    for weapon in (weapons or {}).values():
        if weapon.get("state") == "active":
            return weapon

    return None


def _is_primary_weapon(weapon: dict) -> bool:
    weapon_type = str(weapon.get("type", "")).lower()
    primary_types = [
        "rifle",
        "sniper",
        "sniperrifle",
        "submachine gun",
        "smg",
        "machine gun",
        "machinegun",
        "shotgun",
    ]

    return any(primary_type in weapon_type for primary_type in primary_types)


def _is_secondary_weapon(weapon: dict) -> bool:
    return "pistol" in str(weapon.get("type", "")).lower()


def _count_grenades(weapon_values: list[dict]) -> dict:
    weapon_names = [weapon.get("name", "") for weapon in weapon_values]

    return {
        "total": len([name for name in weapon_names if name in GRENADE_WEAPON_NAMES]),
        "flashbangs": weapon_names.count("weapon_flashbang"),
        "smoke_grenades": weapon_names.count("weapon_smokegrenade"),
        "he_grenades": weapon_names.count("weapon_hegrenade"),
        "fire_grenades": len([name for name in weapon_names if name in {"weapon_molotov", "weapon_incgrenade"}]),
        "decoy_grenades": weapon_names.count("weapon_decoy"),
    }


from __future__ import annotations

from .official import OFFICIAL_DATA_BLOCKS

CONFIG_FILE_NAME = "gamestate_integration_cs2ha.cfg"
CONFIG_NO_TOKEN_FILE_NAME = "gamestate_integration_cs2ha_no_token.cfg"


def build_game_state_config(
    uri: str,
    token: str = "",
    data_blocks: list[str] | None = None,
) -> str:
    blocks = data_blocks or OFFICIAL_DATA_BLOCKS
    lines = [
        '"cs2ha_native_integration"',
        "{",
        f'  "uri" "{_escape_cfg(uri)}"',
        '  "timeout" "5.0"',
        '  "buffer" "0.1"',
        '  "throttle" "0.1"',
        '  "heartbeat" "5.0"',
    ]

    if token:
        lines.extend([
            '  "auth"',
            "  {",
            f'    "token" "{_escape_cfg(token)}"',
            "  }",
        ])

    lines.extend(['  "data"', "  {"])
    for block in blocks:
        lines.append(f'    "{block}" "1"')

    lines.extend(["  }", "}", ""])
    return "\n".join(lines)


def _escape_cfg(value: str) -> str:
    return str(value).replace("\\", "\\\\").replace('"', '\\"')

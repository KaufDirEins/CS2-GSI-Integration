# Official CS2 GSI Coverage

The generated CFG requests every official CS2/CS:GO GSI block used by the original bridge:

```text
provider
map
map_round_wins
round
phase_countdowns
player_id
player_state
player_match_stats
player_weapons
player_position
bomb
allplayers_id
allplayers_state
allplayers_match_stats
allplayers_weapons
allplayers_position
allgrenades
```

## Availability Rules

The integration does not invent restricted world, player, bomb, or grenade data.

Context-dependent blocks include:

- `phase_countdowns`
- `allplayers_position`
- `allgrenades`
- `allplayers`
- `bomb`
- positions and forward vectors

Official timer sensors are available when CS2 sends `phase_countdowns` in the
current payload. If the user explicitly enables experimental timer estimates,
the integration can instead provide local 40-second bomb, 115-second live-round,
and 15-second freezetime fallbacks. The `timer_source` sensor distinguishes
`phase_countdowns`, `estimated`, and `unavailable`.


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

The integration does not invent restricted or missing data.

Context-dependent blocks include:

- `phase_countdowns`
- `allplayers_position`
- `allgrenades`
- `allplayers`
- `bomb`
- positions and forward vectors

Timer sensors are available only when CS2 sends official `phase_countdowns` data in the current payload.


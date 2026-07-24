# Architecture

CS2 GSI Integration is a push-based Home Assistant custom integration.

## Data Flow

```text
CS2 GSI POST
  -> Home Assistant webhook
  -> Cs2HaRuntime
  -> core state merge
  -> derived values
  -> native HA entities
```

## Main Parts

```text
custom_components/cs2ha/config_flow.py
  UI setup and options.

custom_components/cs2ha/__init__.py
  Config entry setup, webhook registration, platform setup.

custom_components/cs2ha/http.py
  Authenticated CFG download view for short-lived signed paths.

custom_components/cs2ha/runtime.py
  Runtime state and push updates.

custom_components/cs2ha/core/
  Pure CS2 GSI logic ported from the Node bridge.

custom_components/cs2ha/sensor.py
custom_components/cs2ha/binary_sensor.py
custom_components/cs2ha/switch.py
  Native Home Assistant entities.
```

## Device Model

- `Counter Strike 2 Stats`
- `Counter Strike 2 Stats Spectated`
- `Counter Strike 2 Stats Round`
- `Counter Strike 2 Stats CT`
- `Counter Strike 2 Stats T`

Own player data is not overwritten by spectated player data.
Payload and GSI block diagnostics are attached to the Round device.


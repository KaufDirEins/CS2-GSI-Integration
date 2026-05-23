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
custom_components/CS2 GSI Integration/config_flow.py
  UI setup and options.

custom_components/CS2 GSI Integration/__init__.py
  Config entry setup, webhook registration, platform setup.

custom_components/CS2 GSI Integration/http.py
  Authenticated CFG download view.

custom_components/CS2 GSI Integration/runtime.py
  Runtime state and push updates.

custom_components/CS2 GSI Integration/core/
  Pure CS2 GSI logic ported from the Node bridge.

custom_components/CS2 GSI Integration/sensor.py
custom_components/CS2 GSI Integration/binary_sensor.py
custom_components/CS2 GSI Integration/switch.py
  Native Home Assistant entities.
```

## Device Model

- `CS2 GSI Integration Bridge`
- `CS2 GSI Integration`
- `CS2 GSI Integration Spectated`
- `CS2 GSI Integration Round`
- `CS2 GSI Integration CT`
- `CS2 GSI Integration T`

Own player data is not overwritten by spectated player data.


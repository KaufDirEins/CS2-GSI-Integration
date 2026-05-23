# CS2 GSI Integration

Native Home Assistant custom integration for CS2 Game State Integration.

CS2 GSI Integration is an independent community project. It is not affiliated with, endorsed by, or sponsored by Valve, Counter-Strike, Steam, Home Assistant, Nabu Casa, or the Open Home Foundation. Counter-Strike, CS2, Steam, and Valve are trademarks or registered trademarks of Valve Corporation.

## 🚀 Features

- Receives CS2 GSI payloads through a Home Assistant webhook directly.
- Keeps player data and spectated player data separated.
- Generates the CS2 `gamestate_integration` CFG with or without token.
- Uses a generated webhook ID and optional GSI token for security.
- Keeps timer data honest: no guessed bomb or round timers.
- Provides English and German Home Assistant translations.

## 📱 Devices & Entities

The integration creates multiple devices in Home Assistant to cleanly separate the incoming data:

- **CS2 GSI Integration**: Bridge diagnostics, webhook statistics, and connection availability.
- **CS2 GSI Integration**: Your own player's data (Health, Armor, Weapons, Ammo, Stats, Match Kills).
- **CS2 GSI Integration Spectated**: Data for the player you are currently spectating (can be toggled on/off via a Switch entity).
- **CS2 GSI Integration Round**: Round phase, bomb status, bomb timer, map name, phase countdowns.
- **CS2 GSI Integration CT** & **CS2 GSI Integration T**: Team scores, players alive, total team health, and alive advantage.

## 📦 Installation With HACS

[![Open your Home Assistant instance and open a repository inside the Home Assistant Community Store.](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=KaufDirEins&repository=CS2-GSI-Integration&category=integration)

1. Open HACS in Home Assistant.
2. Add the repository as a custom repository.
3. Choose category `Integration`.
4. Install `Counter Strike 2 Stats`.
5. Restart Home Assistant.
6. Add `Counter Strike 2 Stats` from `Settings -> Devices & services`.

## 🛠️ Manual Installation

Copy this folder:

```text
custom_components/cs2ha
```

to:

```text
/config/custom_components/cs2ha
```

Restart Home Assistant and add the integration from `Settings -> Devices & services`.

## ⚙️ CS2 CFG Download

After setup, download the generated GSI config file:

1. Go to **Settings → Devices & Services → Counter Strike 2 Stats → Configure**.
2. Click the **"With token"** or **"Without token"** download link in the options dialog.
3. Copy the downloaded CFG to the CS2 machine.

**Windows Path:**
```text
C:\Program Files (x86)\Steam\steamapps\common\Counter-Strike Global Offensive\game\csgo\cfg
```

**Linux Path (e.g. Steam Deck, Ubuntu):**
```text
~/.local/share/Steam/steamapps/common/Counter-Strike Global Offensive/game/csgo/cfg
```

Restart CS2 after copying the file.

## 🔒 How CS2 Sends Data

The generated CFG points CS2 to:

```text
http://<home-assistant-host>:8123/api/webhook/<generated_webhook_id>
```

Home Assistant webhooks do not use normal Home Assistant login. Security is handled through:

- a non-guessable webhook ID
- optional CS2 GSI token in the payload

Use token authentication unless you are testing on a trusted local network.

## ⏱️ Timer Limitations

CS2 does not always send `phase_countdowns`. Valve documents that block as valid for GOTV or spectator contexts.

When CS2 does not send official timer data:

- bomb timer is unavailable
- phase timer is unavailable
- timer source is `unavailable`
- no estimated timer is generated


## 🧑‍💻 Development

```powershell
python -m compileall custom_components tests
python -m unittest discover -s tests
```

Full Home Assistant smoke tests:

```powershell
python -m pip install -r requirements-dev.txt
python -m pytest
```

## 📖 Documentation

- [Configuration](docs/CONFIGURATION.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Official CS2 GSI Coverage](docs/OFFICIAL_GSI.md)
- [Development](docs/DEVELOPMENT.md)

## ⚖️ License

Apache License 2.0. See [LICENSE](LICENSE).

# Configuration

CS2 GSI Integration is configured through Home Assistant's UI.

## Setup Fields

- `Device name`: display name used by the integration.
- `GSI token`: optional token CS2 must include in every payload.
- `Generate token automatically`: creates a stable token when the token field is empty.
- `Publish spectated player data`: publishes watched player data on a separate device.
- `Low health threshold`: threshold for the low-health binary sensor.
- `Low ammo threshold`: threshold for the low-ammo binary sensor.

## Options

Open the integration options to change:

- spectated player publishing
- low-health threshold
- low-ammo threshold
- token behavior

Regenerating the token also regenerates the webhook URL. Download a fresh CFG afterwards.

## CFG Downloads

Open **Settings → Devices & Services → CS2 GSI Integration → Configure**. The options dialog contains download links:

- **With token** – includes the GSI auth token in the config file.
- **Without token** – omits the auth token (works only when token authentication is disabled).

The download links are signed and valid for 5 minutes. Reopen the options dialog to get fresh links.

The no-token CFG works only when token authentication is disabled.


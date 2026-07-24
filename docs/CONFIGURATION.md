# Configuration

CS2 GSI Integration is configured through Home Assistant's UI.

## Setup Fields

- `Integration name`: title of the Home Assistant config entry.
- `GSI token`: optional token CS2 must include in every payload.
- `Generate token automatically`: creates a stable token when the token field is empty.
- `Publish spectated player data`: publishes watched player data on a separate device.
- `Low health threshold`: threshold for the low-health binary sensor.
- `Low ammo threshold`: threshold for the low-ammo binary sensor.
- `Estimate missing timers (Experimental)`: enables local fallback estimates when
  CS2 does not send `phase_countdowns`. Disabled by default.

## Options

Open the integration options to change:

- spectated player publishing
- low-health threshold
- low-ammo threshold
- experimental timer estimates
- token behavior

Regenerating the token also regenerates the webhook URL. Download a fresh CFG afterwards.

## CFG Downloads

Open **Settings → Devices & Services → CS2 GSI Integration → Configure**. The options dialog contains download links:

- **With token** – includes the GSI auth token in the config file.
- **Without token** – omits the auth token (works only when token authentication is disabled).

Right-click the required link and select **Save link as...**. A normal
left-click can return to the Home Assistant dashboard with some HTTPS
reverse-proxy configurations even though the signed download URL is valid.

The download links are authenticated Home Assistant signed paths and are valid
for 5 minutes. They also stop working after a Home Assistant restart. Reopen
the options dialog to get fresh links.

The no-token CFG works only when token authentication is disabled.

## Timer Estimates

Official `phase_countdowns` data is always preferred. When experimental timer
estimates are enabled and official data is missing, the integration assumes:

- 40 seconds after the bomb is planted
- 115 seconds for a live round
- 15 seconds for freezetime

These values can differ on custom servers. The `timer_source` sensor reports
`phase_countdowns`, `estimated`, or `unavailable`.


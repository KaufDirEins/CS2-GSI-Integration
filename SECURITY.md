# Security

Home Assistant webhooks do not require normal Home Assistant authentication. CS2 GSI Integration protects incoming data with:

- a generated webhook ID
- optional CS2 GSI token validation

Treat webhook IDs and GSI tokens as secrets.

Generated CFG downloads use authenticated Home Assistant signed paths. The
links expire after five minutes and become invalid when Home Assistant restarts.

Do not publish:

- Home Assistant tokens
- GSI tokens
- webhook IDs
- full logs with raw CS2 payloads


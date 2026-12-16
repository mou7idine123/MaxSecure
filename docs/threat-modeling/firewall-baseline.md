# Firewall Security Baseline

## Current Status

UFW is currently inactive on the MaxSecure server.

The effective nftables and iptables rules require further inspection before concluding that host-level packet filtering is absent.

## Network-Facing Services

| Service | Port | Listening scope |
|---|---|---|
| OpenSSH | TCP 22 | All interfaces |
| Nginx | TCP 80 | All interfaces |
| Gunicorn | TCP 8000 | Loopback only |
| PostgreSQL | TCP 5432 | Loopback only |

## Identified Security Gap

An active UFW firewall policy has not yet been implemented.

## Planned Countermeasures

- Default-deny incoming traffic policy.
- Explicit authorization of required services.
- Restricted administrative access.
- IPv4 and IPv6 filtering.
- Firewall event logging.
- Snort IDS/IPS integration.
- Network security validation.

## Status

Initial firewall assessment documented.

Firewall configuration is intentionally deferred until Phase 07 — Firewall and Network Hardening.

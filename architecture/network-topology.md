# MaxSecure — Network Architecture

## Current Infrastructure

```mermaid
flowchart TD
    Internet((Internet))
    Host[Physical Ubuntu Host]
    Network[Multipass Virtual Network<br/>10.97.0.0/24]
    VM[MaxSecure2<br/>Ubuntu Server 24.04 LTS<br/>10.97.0.140/24]

    Internet --- Host
    Host --- Network
    Network --- VM
```

## Network Components

| Component | Address |
|---|---|
| Virtual network | 10.97.0.0/24 |
| Default gateway | 10.97.0.1 |
| MaxSecure server | 10.97.0.140 |
| Server interface | eth0 |

## Trust Boundaries

- External Internet
- Physical administration and testing host
- Virtual laboratory network
- Target Linux server

## Planned Security Architecture

The following security components are planned but have not yet been deployed:

```mermaid
flowchart TD
    Host[Administration and Testing Host]
    Network[Virtual Network]
    Firewall[Firewall]
    Snort[Snort IDS/IPS]
    Services[Protected Server Services]
    Monitoring[Host Security Monitoring]
    Logs[Security Logs]

    Host --> Network
    Network --> Firewall
    Firewall --> Snort
    Snort --> Services
    Services --> Monitoring
    Snort --> Logs
    Monitoring --> Logs
```

This future architecture is conceptual. The actual inline inspection mechanism and packet flow will be defined during the IDS/IPS implementation phase.

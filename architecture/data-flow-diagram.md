# MaxSecure — Data Flow Diagram

## 1. Objective

Document the data flows, external entities, processes and data stores of the deployed MaxSecure infrastructure to support systematic threat identification using STRIDE.

## 2. Level 0 — Context Diagram

```mermaid
flowchart LR
    User[Standard User]
    Admin[Portal Administrator]
    SysAdmin[System Administrator]
    Portal((MaxSecure Infrastructure))

    User -->|Authentication and support requests| Portal
    Portal -->|Dashboard and ticket information| User

    Admin -->|Administrative requests| Portal
    Portal -->|Users, tickets and security events| Admin

    SysAdmin -->|SSH administration| Portal
    Portal -->|System output| SysAdmin
```

## 3. Level 1 — Detailed Data Flow Diagram

```mermaid
flowchart TD
    User[Standard User]
    Admin[Portal Administrator]
    SysAdmin[System Administrator]

    subgraph VM["MaxSecure2 Virtual Machine"]

        subgraph Entry["Network Entry Points"]
            Nginx["P01 - Nginx :80"]
            SSH["P04 - OpenSSH :22"]
        end

        subgraph App["Application Layer"]
            Gunicorn["P02 - Gunicorn :8000"]
            Flask["P03 - Flask Application"]
        end

        subgraph DB["PostgreSQL - Loopback :5432"]
            Users[("D01 - Users")]
            Tickets[("D02 - Tickets")]
            Events[("D03 - Security Events")]
        end

        Secrets[("D04 - Environment Secrets")]
        Journal[("D05 - Systemd Journal")]
        NginxLogs[("D06 - Nginx Logs")]
        OS["Ubuntu System Resources"]

    end

    User <-->|HTTP| Nginx
    Admin <-->|HTTP| Nginx
    SysAdmin <-->|SSH| SSH

    Nginx <-->|Local HTTP| Gunicorn
    Gunicorn <-->|WSGI| Flask

    Flask <-->|SQL| Users
    Flask <-->|SQL| Tickets
    Flask <-->|Security Events| Events

    Secrets -->|Application Configuration| Flask
    Flask -->|Application Logs| Journal
    Nginx -->|Access and Error Logs| NginxLogs

    SSH -->|Administrative Operations| OS
    SSH -->|Authentication Logs| Journal
```

## 4. Data Flow Inventory

| Flow ID | Source | Destination | Data | Protection |
|---|---|---|---|---|
| F01 | User | Nginx | Credentials and HTTP requests | No TLS yet |
| F02 | Portal Administrator | Nginx | Administrative requests | No TLS yet |
| F03 | Nginx | Gunicorn | Proxied HTTP requests | Loopback isolation |
| F04 | Gunicorn | Flask | WSGI requests | Local process boundary |
| F05 | Flask | PostgreSQL | SQL queries and application data | Dedicated role, loopback |
| F06 | Environment file | Flask | Database password and signing key | Filesystem permissions |
| F07 | Flask | Security events table | Security event records | Database access controls |
| F08 | Flask | Systemd journal | Application logs | Local logging |
| F09 | Nginx | Nginx logs | HTTP access and error records | Local filesystem |
| F10 | System Administrator | OpenSSH | Administrative commands | SSH encryption |
| F11 | OpenSSH | Ubuntu resources | Administrative operations | Linux permissions |

## 5. Sensitive Data Flows

The following flows require particular attention:

- User credentials transmitted over HTTP.
- Session cookies exchanged between browsers and the application.
- Administrative operations performed through SSH.
- Database credentials loaded from the environment file.
- SQL queries containing application data.
- Security events and system audit records.

## 6. Preliminary Security Observations

- HTTP traffic is not yet encrypted.
- Gunicorn and PostgreSQL are restricted to loopback interfaces.
- SSH provides encrypted remote administration.
- Application secrets are protected by filesystem permissions.
- Security logs are currently stored locally.
- Network intrusion detection and prevention have not yet been deployed.

## 7. Scope and Limitations

This diagram represents the current application deployment.

Future security components such as Snort, advanced firewall policies, centralized monitoring, Docker and CI/CD pipelines are intentionally excluded from the current-state diagram.

The diagram is a logical representation of the architecture, rather than a packet-level network capture.

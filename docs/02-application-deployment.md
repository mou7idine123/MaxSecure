# Phase 02 — Application and Service Deployment

## 1. Overview

The objective of this phase is to transform a clean Ubuntu Server instance into a functional enterprise-style application environment that will serve as the foundation for subsequent security engineering and DevSecOps operations.

Instead of hardening an empty operating system, MaxSecure provides a realistic application stack with multiple services, authentication mechanisms, database interactions, network entry points, and security monitoring opportunities.

## 2. Objectives

- Deploy Nginx as a reverse proxy.
- Provision a PostgreSQL database.
- Develop a functional IT support application.
- Implement authentication and role-based authorization.
- Deploy the application using Gunicorn.
- Manage application availability through Systemd.
- Implement application-level security event logging.
- Validate network exposure and service isolation.
- Establish a pre-hardening resource baseline.
- Create a recovery point before advanced security modifications.

## 3. Technology Stack

| Component | Technology | Version |
|---|---|---|
| Virtualization | Multipass | Host installation |
| Operating system | Ubuntu Server | 24.04.5 LTS |
| Web server | Nginx | 1.24.0 |
| Database | PostgreSQL | 16.16 |
| Programming language | Python | 3.12.3 |
| Backend framework | Flask | 3.1.3 |
| WSGI server | Gunicorn | 27.0.1 |
| Database driver | Psycopg | 3.3.10 |
| Authentication | Flask-Login | 0.6.3 |
| Form validation | Flask-WTF | 1.3.0 |
| Configuration management | Python-dotenv | 1.2.4 |
| Service management | Systemd | Native |

## 4. Infrastructure Architecture

```mermaid
flowchart TD
    Client[Client Browser]
    Host[Physical Ubuntu Host]
    Network[Multipass Virtual Network]
    Nginx[Nginx Reverse Proxy :80]
    Gunicorn[Gunicorn 127.0.0.1:8000]
    Flask[MaxSecure Flask Application]
    PostgreSQL[PostgreSQL 127.0.0.1:5432]
    Journal[Systemd Journal]
    Events[Security Events Table]
    SSH[OpenSSH :22]

    Client --> Network
    Host --> Network
    Network --> Nginx
    Network --> SSH
    Nginx --> Gunicorn
    Gunicorn --> Flask
    Flask --> PostgreSQL
    Flask --> Events
    Flask --> Journal
```

### Network Configuration

| Parameter | Value |
|---|---|
| VM hostname | maxsecure2 |
| IPv4 address | 10.97.0.140 |
| Network | 10.97.0.0/24 |
| Default gateway | 10.97.0.1 |
| Network interface | eth0 |
| IP assignment | DHCP |

The laboratory uses a private virtual network. The assigned IP address may change.

## 5. Core Services Installation

The application infrastructure was installed using the Ubuntu package manager.

```bash
sudo apt update

sudo apt install -y \
    nginx \
    postgresql \
    postgresql-contrib \
    python3 \
    python3-pip \
    python3-venv
```

### Validation

```bash
nginx -v
psql --version
python3 --version
pg_lsclusters
systemctl status nginx --no-pager
```

![Installed service versions](../evidence/screenshots/02-application-deployment/01-services-versions.png)

## 6. Database Provisioning

A dedicated PostgreSQL application identity was created to avoid using the default PostgreSQL superuser.

| Property | Value |
|---|---|
| Database | maxsecure_db |
| Application role | maxsecure_app |
| Database port | 5432 |
| Listening scope | Loopback |
| Superuser privileges | Disabled |
| Role creation privileges | Disabled |
| Database creation privileges | Disabled |

### Provisioning Commands

```sql
CREATE ROLE maxsecure_app WITH LOGIN;
```

The password was configured interactively using:

```sql
\password maxsecure_app
```

The application database was then created:

```sql
CREATE DATABASE maxsecure_db OWNER maxsecure_app;
```

### Authentication Validation

```bash
psql -h 127.0.0.1 \
    -U maxsecure_app \
    -d maxsecure_db -W
```

```sql
SELECT current_user, current_database();
```

The application role successfully authenticated without administrative PostgreSQL privileges.

![Database authentication](../evidence/screenshots/02-application-deployment/06-database-authentication.png)

## 7. Database Schema

The application uses a relational database consisting of three primary tables.

```mermaid
erDiagram
    USERS ||--o{ TICKETS : creates
    USERS o|--o{ SECURITY_EVENTS : generates

    USERS {
        int id PK
        varchar username UK
        varchar email UK
        text password_hash
        varchar role
        boolean is_active
        timestamp created_at
    }

    TICKETS {
        int id PK
        int user_id FK
        varchar title
        text description
        varchar status
        timestamp created_at
    }

    SECURITY_EVENTS {
        bigint id PK
        int user_id FK
        varchar event_type
        inet source_ip
        text details
        timestamp created_at
    }
```

### Database Security Features

- Primary and foreign key constraints.
- Unique username and email constraints.
- Password hashes instead of plaintext passwords.
- Restricted user role values.
- Restricted ticket status values.
- Indexed ticket ownership and security event fields.

The complete database schema is available in:

[`app/migrations/001_initial_schema.sql`](../app/migrations/001_initial_schema.sql)

![Database schema validation](../evidence/screenshots/02-application-deployment/08-database-schema.png)

## 8. Application Development

MaxSecure Portal is an internal IT support application designed to provide realistic business functionality and meaningful cybersecurity testing opportunities.

### Functional Features

- User registration.
- User authentication and logout.
- Personal support ticket dashboard.
- Ticket creation and consultation.
- Administrator dashboard.
- Ticket status management.
- Application security event monitoring.
- Database health-check endpoint.

### Source Code Organization

```text
app/
├── app.py
├── config.py
├── database.py
├── models.py
├── forms.py
├── requirements.txt
├── .env.example
├── migrations/
│   └── 001_initial_schema.sql
├── templates/
└── static/
    └── css/
        └── style.css
```

### Application Preview

![User dashboard](../evidence/screenshots/02-application-deployment/11-user-dashboard.png)

## 9. Application Security Controls

| Security control | Implementation |
|---|---|
| Password protection | Werkzeug scrypt password hashing |
| SQL injection prevention | Parameterized Psycopg queries |
| CSRF protection | Flask-WTF CSRFProtect |
| Authentication | Flask-Login |
| Authorization | Server-side access checks |
| Role-based access control | Administrator authorization decorator |
| IDOR protection | Ticket ownership verification |
| Input validation | WTForms validators |
| Output escaping | Jinja2 automatic HTML escaping |
| Secrets management | Protected environment file |
| Session protection | HttpOnly and SameSite cookies |
| Debug protection | Debug mode disabled |
| Request size restriction | Maximum request body of 1 MiB |
| Security logging | PostgreSQL and Systemd journal |

These controls establish the initial application security posture. Their effectiveness will be evaluated further through automated security regression tests and subsequent hardening.

## 10. Linux Service Account

The application runs under a dedicated Linux service identity named `maxsecure`.

```bash
sudo useradd --system \
    --user-group \
    --home-dir /opt/maxsecure \
    --shell /usr/sbin/nologin \
    maxsecure
```

### Identity Separation

| Identity | Responsibility |
|---|---|
| ubuntu | Server administration |
| maxsecure | Application execution |
| maxsecure_app | Database access |
| postgres | Database administration |
| www-data | Nginx worker processes |

This separation reduces unnecessary privileges and limits the application process's access to administrative resources.

## 11. Python Environment

A dedicated Python virtual environment was created:

```bash
python3 -m venv /opt/maxsecure/venv
```

Application dependencies are documented in `app/requirements.txt`.

Dependency versions are pinned to improve reproducibility. Complete dependency locking and vulnerability scanning will be implemented during subsequent DevSecOps phases.

## 12. Secure Application Deployment

The application source code was transferred from the development host to the virtual machine using Multipass.

### Deployment Paths

| Component | Location |
|---|---|
| Application | /opt/maxsecure/app |
| Virtual environment | /opt/maxsecure/venv |
| Environment secrets | /opt/maxsecure/app/.env |
| Systemd configuration | /etc/systemd/system/maxsecure.service |
| Nginx configuration | /etc/nginx/sites-available/maxsecure |

The deployed application source code is owned by root and readable by the dedicated application group.

The application account cannot modify its own source code under the configured filesystem permissions.

The environment file uses the following permissions:

```text
-rw-r----- root maxsecure
```

Database passwords and Flask secret keys are excluded from version control.

## 13. Gunicorn Deployment

Gunicorn provides the WSGI interface between Nginx and Flask.

The application runs using two workers and listens exclusively on:

```text
127.0.0.1:8000
```

Direct network access to Gunicorn is not required.

The optional Gunicorn control socket was disabled because application lifecycle management is handled by Systemd.

## 14. Systemd Service Management

The application is managed through a persistent Systemd service.

```bash
sudo systemctl enable --now maxsecure
```

### Service Management Commands

```bash
systemctl status maxsecure
sudo systemctl restart maxsecure
sudo journalctl -u maxsecure
```

Systemd provides:

- Automatic application startup.
- Service restart after failures.
- Non-root process execution.
- Centralized application logging.
- Explicit working directory configuration.

The service configuration is available at:

[`deployment/systemd/maxsecure.service`](../deployment/systemd/maxsecure.service)

## 15. Nginx Reverse Proxy

Nginx receives client requests and forwards them to Gunicorn.

```nginx
location / {
    proxy_pass http://127.0.0.1:8000;

    proxy_http_version 1.1;

    proxy_set_header Host $host;
    proxy_set_header X-Real-IP $remote_addr;
    proxy_set_header X-Forwarded-For $remote_addr;
    proxy_set_header X-Forwarded-Proto $scheme;
}
```

Client-provided forwarding headers are replaced with values supplied by Nginx.

Flask uses ProxyFix configured for one trusted reverse proxy.

This configuration assumes that Gunicorn receives requests only from the trusted local proxy or other trusted local processes.

The complete configuration is available at:

[`deployment/nginx/maxsecure.conf`](../deployment/nginx/maxsecure.conf)

## 16. Network Exposure

| Service | Port | Listening scope |
|---|---|---|
| SSH | TCP 22 | Network interfaces |
| HTTP | TCP 80 | Network interfaces |
| Gunicorn | TCP 8000 | Loopback only |
| PostgreSQL | TCP 5432 | Loopback only |
| DNS resolver | TCP/UDP 53 | Loopback |

### Verification Command

```bash
sudo ss -tulnp
```

The backend application server and database are not directly exposed through external network interfaces.

Actual network reachability will be assessed during the baseline security audit.

## 17. Application Health Validation

The complete application stack was tested through its health-check endpoint.

```bash
curl -i http://10.97.0.140/api/health
```

Expected response:

```http
HTTP/1.1 200 OK
```

```json
{
    "database": "connected",
    "status": "healthy"
}
```

This validates communication between the client, Nginx, Gunicorn, Flask and PostgreSQL.

![Application health check](../evidence/screenshots/02-application-deployment/10-application-health-check.png)

## 18. Security Event Monitoring

The application records security-relevant events in PostgreSQL and the Systemd journal.

Supported event types include:

| Event | Description |
|---|---|
| registration_success | Successful account registration |
| login_success | Successful authentication |
| login_failure | Failed authentication |
| logout | User logout |
| ticket_created | Support ticket creation |
| ticket_status_updated | Administrative ticket modification |
| unauthorized_admin_access | Unauthorized administration attempt |
| unauthorized_ticket_access | Unauthorized ticket access |

### Event Inspection

```sql
SELECT
    id,
    user_id,
    event_type,
    source_ip,
    created_at
FROM security_events
ORDER BY id DESC
LIMIT 20;
```

![Application security events](../evidence/screenshots/02-application-deployment/13-security-events.png)

The event monitoring system is an application-level logging mechanism. It is not yet a complete SIEM, IDS or tamper-resistant auditing solution.

## 19. Functional and Security Validation

| Test | Expected result | Validation status |
|---|---|---|
| Application availability | HTTP 200 | Verified |
| Database connectivity | Successful SQL query | Verified |
| Frontend rendering | Dashboard displayed | Verified |
| User authentication | Authenticated dashboard | Verified |
| User registration | Account created | Operator reported |
| Ticket creation | Ticket persisted | Operator reported |
| Administrator access | Authorized dashboard | Operator reported |
| RBAC protection | HTTP 403 | Operator reported |
| IDOR protection | HTTP 404 | Operator reported |
| Security event logging | Events recorded | Operator reported |
| CSRF protection | Invalid token rejected | Further evidence required |
| Automatic service startup | Service available after reboot | Operator reported |

Individual security test results should be supported by screenshots or automated test reports.

## 20. Troubleshooting and Lessons Learned

### Issue 01 — Multipass File Transfer

An application archive stored in the physical host's `/tmp` directory could not be accessed by Multipass.

**Resolution:** create the deployment archive in the user's home directory and transfer it from there.

### Issue 02 — PostgreSQL Authentication Failure

The application initially encountered a password authentication failure for `maxsecure_app`.

**Resolution:** correct the database password configuration and verify authentication using Psycopg.

### Issue 03 — Gunicorn Working Directory

Gunicorn initially failed because the dedicated application account could not access `/home/ubuntu`.

**Resolution:** launch Gunicorn from `/opt/maxsecure/app` and define an explicit Systemd working directory.

### Issue 04 — Gunicorn Control Socket

Gunicorn attempted to create a control socket inside a root-owned directory.

**Resolution:** disable the optional management socket using `--no-control-socket`, preserving the restricted filesystem permissions.

### Issue 05 — Systemd Service Naming

The virtual machine name was initially confused with the application service name.

**Resolution:** manage the application using `maxsecure.service` rather than `maxsecure2.service`.

These incidents demonstrate practical Linux troubleshooting, privilege separation and secure deployment practices.

## 21. Pre-Hardening Resource Baseline

Measurements collected on December 16, 2026.

| Metric | Clean infrastructure | Application deployed |
|---|---:|---:|
| Total RAM | 1.9 GiB | 1.9 GiB |
| Used RAM | 338 MiB | 370 MiB |
| Available RAM | 1.6 GiB | 1.6 GiB |
| Disk usage | 1.9 GiB | 2.4 GiB |
| Disk utilization | 8% | 11% |
| Swap | None | None |

The deployed application remains lightweight, leaving resources available for subsequent security tooling.

These measurements represent idle resource consumption rather than controlled performance benchmarks.

![Pre-hardening resource baseline](../evidence/screenshots/02-application-deployment/15-pre-hardening-resource-baseline.png)

## 22. Recovery Strategy

Two infrastructure recovery points are defined:

| Snapshot | Purpose |
|---|---|
| phase01-clean | Clean Ubuntu infrastructure |
| phase02-app-deployed | Application environment before advanced hardening |

The application deployment snapshot can be restored using:

```bash
multipass stop maxsecure2
multipass restore maxsecure2.phase02-app-deployed
multipass start maxsecure2
```

Restoring a snapshot reverts subsequent virtual machine changes. Snapshots do not replace independent backups.

## 23. Known Security Limitations

The current environment is an initial application deployment, not a fully hardened production system.

Outstanding security improvements include:

- HTTPS and TLS enforcement.
- Secure session cookies over HTTPS.
- Authentication rate limiting.
- Authentication timing protections.
- Granular firewall policies.
- Database ownership and runtime privilege separation.
- Advanced Systemd sandboxing.
- HTTP security headers and Content Security Policy.
- Dependency vulnerability scanning.
- Centralized and tamper-resistant logging.
- Network intrusion detection and prevention.
- Automated backup and recovery testing.
- Automated security regression testing.
- Infrastructure automation and CI/CD security.

These limitations will be addressed through subsequent phases.

## 24. Next Phase

Phase 03 — Threat Modeling

The next phase will identify critical assets, attack surfaces, trust boundaries and potential threats using the STRIDE methodology.

The resulting threat model will guide the baseline security audit and the selection of appropriate security countermeasures.

## 25. Conclusion

Phase 02 establishes a realistic enterprise-style application infrastructure for the MaxSecure cybersecurity and DevSecOps laboratory.

The environment provides a functional foundation for Linux hardening, PostgreSQL security, web application security, network defense, Snort IDS/IPS, incident response and automated security engineering.

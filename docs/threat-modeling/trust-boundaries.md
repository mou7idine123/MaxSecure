# MaxSecure — Trust Boundary Analysis

## 1. Objective

Identify the security boundaries separating external entities, network services, application processes, privileged identities and sensitive data stores.

## 2. Trust Boundary Inventory

| ID | Boundary | Security concern |
|---|---|---|
| TB01 | Client to virtual network and server | Untrusted network traffic |
| TB02 | Network to Nginx | Malicious HTTP requests |
| TB03 | Nginx to Gunicorn | Forwarded header trust |
| TB04 | Unauthenticated to authenticated application | Identity verification |
| TB05 | Standard user to administrator | Unauthorized privilege escalation |
| TB06 | Flask to PostgreSQL | Database access and permissions |
| TB07 | Application process to operating system | Host compromise |
| TB08 | Application process to environment secrets | Credential disclosure |
| TB09 | System administrator to Ubuntu | Privileged remote administration |
| TB10 | Application to security logs | Log integrity and accountability |
| TB11 | Development host to deployment environment | Source code and deployment integrity |
| TB12 | Running system to recovery snapshots | Recovery integrity |

## 3. Trust Boundary Diagram

```mermaid
flowchart TD
    Client["Untrusted Client"]
    SysAdmin["System Administrator"]

    subgraph VM["Virtual Machine Boundary"]
        Nginx["Network-Facing Nginx"]
        SSH["OpenSSH"]

        subgraph Backend["Internal Application Boundary"]
            Flask["Gunicorn / Flask"]
            User["Authenticated User"]
            Admin["Administrator"]
        end

        subgraph Data["Sensitive Data Boundary"]
            DB[("PostgreSQL")]
            Secrets[("Environment Secrets")]
            Logs[("Security Logs")]
        end

        OS["Privileged Operating System"]
    end

    Client -->|TB02: HTTP| Nginx
    Nginx -->|TB03: Reverse Proxy| Flask
    Flask -->|TB04: Authentication| User
    User -->|TB05: Authorization| Admin
    Flask -->|TB06: Database Access| DB
    Secrets -->|TB08: Secret Loading| Flask
    Flask -->|TB10: Logging| Logs
    Flask -.->|TB07: Restricted OS Access| OS
    SysAdmin -->|TB09: SSH| SSH
    SSH --> OS
```

## 4. Existing Boundary Controls

| Boundary | Existing control |
|---|---|
| Client to application | Input validation |
| Nginx to backend | Loopback binding and proxy header replacement |
| Authentication | Flask-Login and password hashing |
| User to administrator | Server-side RBAC |
| Application to database | Dedicated PostgreSQL role |
| Application to operating system | Non-root Linux service account |
| Application to secrets | Restricted file permissions |
| Administrative access | SSH public key authentication |

## 5. Planned Boundary Improvements

| Boundary | Planned improvement |
|---|---|
| Network boundary | Firewall policies and Snort IDS/IPS |
| HTTP boundary | HTTPS, TLS and security headers |
| Authentication boundary | Rate limiting and enhanced session protection |
| Database boundary | Separation of database ownership and runtime privileges |
| Operating system boundary | AppArmor and Systemd sandboxing |
| Logging boundary | Centralized and tamper-resistant logging |
| Deployment boundary | CI/CD security checks and automated deployment |
| Recovery boundary | Independent backups and restoration testing |

## 6. Security Assumptions

- External client input must be considered untrusted.
- Authentication does not automatically grant administrative authorization.
- Loopback isolation reduces network exposure but does not eliminate local threats.
- A compromised application process may access its own runtime secrets.
- Local security logs may be modified following sufficient privilege escalation.
- Recovery snapshots require protection against unauthorized modification.

## 7. Conclusion

The identified trust boundaries establish the foundation for STRIDE threat modeling.

Each boundary will be evaluated for spoofing, tampering, repudiation, information disclosure, denial of service and elevation of privilege threats.

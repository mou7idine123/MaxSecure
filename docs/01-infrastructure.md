# Phase 01 — Infrastructure Provisioning

## 1. Objective

Provision and validate a lightweight, reproducible Ubuntu Server environment for security hardening, monitoring, intrusion detection and prevention, and DevSecOps experimentation.

## 2. Infrastructure Specifications

| Component | Specification |
|---|---|
| Virtualization platform | Multipass |
| Instance name | maxsecure2 |
| Operating system | Ubuntu Server 24.04.5 LTS |
| CPU | 2 vCPU |
| Available system memory | 1.9 GiB |
| Usable root filesystem | 24.1 GiB |
| Initial disk usage | 1.9 GiB |
| Initial memory usage | Approximately 338–361 MiB |
| Swap | None |
| Instance state | Running |

## 3. Network Configuration

| Parameter | Value |
|---|---|
| Network interface | eth0 |
| IPv4 address | 10.97.0.140/24 |
| Network | 10.97.0.0/24 |
| Default gateway | 10.97.0.1 |
| IP assignment | DHCP |

The instance uses a private IPv4 address. Its assigned address may change depending on the virtual network configuration.

## 4. System Verification

The following commands were executed inside the virtual machine:

```bash
hostname
cat /etc/os-release
free -h
nproc
df -h /
ip a
ip route
```

All observed system specifications were consistent with the laboratory requirements.

## 5. Connectivity Validation

| Test | Result | Status |
|---|---|---|
| Default gateway connectivity | 0% packet loss | PASS |
| Gateway average latency | 0.627 ms | PASS |
| External IPv4 connectivity | 0% packet loss | PASS |
| Internet average latency | 379.927 ms | PASS — variable latency |
| DNS resolution | Successful | PASS |
| HTTPS connectivity | HTTP/2 200 | PASS |
| Host-to-VM connectivity | 0% packet loss | PASS |
| Host-to-VM average latency | 0.613 ms | PASS |

### Validation Commands

Inside the virtual machine:

```bash
ping -c 4 10.97.0.1
ping -c 4 1.1.1.1
getent hosts ubuntu.com
curl -I https://ubuntu.com
```

From the physical host:

```bash
ping -c 4 10.97.0.140
multipass info maxsecure2
```

## 6. Recovery Snapshot

A clean infrastructure snapshot was created before applying security modifications.

Snapshot name: `phase01-clean`

### Snapshot Creation

```bash
multipass stop maxsecure2
multipass snapshot maxsecure2 --name phase01-clean
multipass start maxsecure2
```

### Recovery Procedure

```bash
multipass stop maxsecure2
multipass restore maxsecure2.phase01-clean
multipass start maxsecure2
```

Restoring the snapshot reverts subsequent changes to the virtual machine. Snapshots do not replace independent backups.

## 7. Security Considerations

- The infrastructure has not yet undergone a formal security audit.
- Firewall hardening and SSH hardening will be implemented in subsequent phases.
- Snort IDS/IPS will be introduced during the network defense phases.
- Resource consumption will be monitored to accommodate the limited memory allocation.
- Security testing will be restricted to authorized laboratory assets.

## 8. Validation Checklist

- [x] Virtual machine provisioned
- [x] Operating system verified
- [x] CPU and memory verified
- [x] Disk capacity verified
- [x] Network configuration verified
- [x] Default gateway connectivity verified
- [x] Internet connectivity verified
- [x] DNS resolution verified
- [x] HTTPS connectivity verified
- [x] Host-to-VM communication verified
- [x] Recovery snapshot created

## 9. Conclusion

The MaxSecure infrastructure has been successfully provisioned and validated. The laboratory is ready for threat modeling and baseline security assessment.

**Technical validation completed — December 16, 2026.**

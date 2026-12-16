#!/usr/bin/env bash

# MaxSecure Security Inventory
# Read-only infrastructure and security assessment

set -uo pipefail

export LC_ALL=C

section() {
    printf '\n%s\n' \
        "============================================================"

    printf '%s\n' "$1"

    printf '%s\n' \
        "============================================================"
}

run() {
    printf '\n$'
    printf ' %q' "$@"
    printf '\n'

    if "$@"; then
        return 0
    else
        local rc=$?
        echo "[WARNING] Command failed: exit code $rc"
        return 0
    fi
}

if [[ "$EUID" -ne 0 ]]; then
    echo "[ERROR] Run this inventory script with sudo."
    exit 1
fi

section "MAXSECURE SECURITY INVENTORY"

echo "Generated: $(date -u '+%Y-%m-%d %H:%M:%S UTC')"
echo "Hostname: $(hostname)"
echo "Inventory version: 1.0"

section "01 - SYSTEM INFORMATION"

run hostnamectl
run cat /etc/os-release
run uname -r
run uptime

section "02 - RESOURCE INVENTORY"

run free -h
run nproc
run df -h /
run lscpu

section "03 - NETWORK CONFIGURATION"

run ip -br address
run ip route
run ip -6 route

section "04 - LISTENING NETWORK PORTS"

run ss -tulnp

section "05 - RUNNING SERVICES"

run systemctl list-units \
    --type=service \
    --state=running \
    --no-pager

section "06 - ENABLED SERVICES"

run systemctl list-unit-files \
    --type=service \
    --state=enabled \
    --no-pager

section "07 - USER ACCOUNTS"

getent passwd | awk -F: \
    '$7 ~ /\/(bash|sh|zsh)$/ {
        print "User:", $1,
              "UID:", $3,
              "Shell:", $7
    }'

section "08 - PRIVILEGED ACCOUNTS"

run getent group sudo
run getent group root

section "09 - SSH SECURITY"

if command -v sshd >/dev/null 2>&1; then

    sshd -T | grep -E \
    '^(port|permitrootlogin|passwordauthentication|pubkeyauthentication|maxauthtries|permitemptypasswords|x11forwarding|allowtcpforwarding|loglevel) '

else
    echo "[INFO] OpenSSH server not installed."
fi

section "10 - FIREWALL STATUS"

if command -v ufw >/dev/null 2>&1; then
    run ufw status verbose
else
    echo "[INFO] UFW not installed."
fi

if command -v nft >/dev/null 2>&1; then
    run nft list ruleset
fi

if command -v iptables >/dev/null 2>&1; then
    run iptables -S
fi

if command -v ip6tables >/dev/null 2>&1; then
    run ip6tables -S
fi

section "11 - SENSITIVE FILE PERMISSIONS"

FILES=(
    "/etc/passwd"
    "/etc/shadow"
    "/etc/sudoers"
    "/etc/ssh/sshd_config"
    "/opt/maxsecure"
    "/opt/maxsecure/app"
    "/opt/maxsecure/app/.env"
    "/opt/maxsecure/app/app.py"
    "/opt/maxsecure/venv"
    "/etc/systemd/system/maxsecure.service"
    "/etc/nginx/sites-available/maxsecure"
)

for file in "${FILES[@]}"; do

    if [[ -e "$file" ]]; then
        stat -c '%A %a %U:%G %n' "$file"
    else
        echo "[INFO] Missing: $file"
    fi

done

section "12 - KERNEL SECURITY PARAMETERS"

PARAMETERS=(
    "kernel.randomize_va_space"
    "kernel.kptr_restrict"
    "kernel.dmesg_restrict"
    "kernel.yama.ptrace_scope"
    "fs.protected_hardlinks"
    "fs.protected_symlinks"
    "net.ipv4.ip_forward"
    "net.ipv4.tcp_syncookies"
    "net.ipv4.conf.all.accept_redirects"
    "net.ipv4.conf.all.send_redirects"
    "net.ipv4.conf.all.rp_filter"
    "net.ipv6.conf.all.accept_redirects"
)

for parameter in "${PARAMETERS[@]}"; do
    run sysctl "$parameter"
done

section "13 - SECURITY TOOLS INVENTORY"

TOOLS=(
    ufw
    nft
    fail2ban-client
    auditctl
    aide
    aa-status
    snort
    lynis
    docker
    openssl
)

for tool in "${TOOLS[@]}"; do

    if command -v "$tool" >/dev/null 2>&1; then
        echo "[INSTALLED] $tool"
    else
        echo "[NOT FOUND] $tool"
    fi

done

section "14 - SECURITY SERVICE STATUS"

SECURITY_SERVICES=(
    apparmor
    auditd
    fail2ban
    snort
    docker
    unattended-upgrades
)

for service in "${SECURITY_SERVICES[@]}"; do

    state=$(systemctl is-active "$service" 2>/dev/null || true)

    printf '%-25s %s\n' "$service" "$state"

done

section "15 - APPLICATION SERVICES"

for service in nginx postgresql maxsecure ssh; do

    state=$(systemctl is-active "$service" 2>/dev/null || true)

    printf '%-25s %s\n' "$service" "$state"

done

if command -v pg_lsclusters >/dev/null 2>&1; then
    run pg_lsclusters
fi

section "16 - APPLICATION HEALTH CHECK"

run curl --fail --silent --show-error \
    --max-time 10 \
    http://127.0.0.1/api/health

section "17 - PROCESS RESOURCE USAGE"

ps -eo pid,user,comm,%cpu,%mem,rss \
    --sort=-rss | head -15

section "18 - TIME SYNCHRONIZATION"

run timedatectl status

section "INVENTORY COMPLETED"

echo "No system configuration changes were applied."
echo "Review findings before implementing security controls."

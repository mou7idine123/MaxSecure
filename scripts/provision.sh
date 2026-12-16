#!/usr/bin/env bash

set -euo pipefail

VM_NAME="${1:-maxsecure2}"

CPU=2
MEMORY="2G"
DISK="25G"
IMAGE="24.04"

if ! command -v multipass >/dev/null 2>&1; then
    echo "[ERROR] Multipass is not installed."
    exit 1
fi

if multipass info "$VM_NAME" >/dev/null 2>&1; then
    echo "[INFO] Instance already exists."
    multipass info "$VM_NAME"
    exit 0
fi

echo "[INFO] Provisioning MaxSecure infrastructure..."

multipass launch "$IMAGE" \
    --name "$VM_NAME" \
    --cpus "$CPU" \
    --memory "$MEMORY" \
    --disk "$DISK"

echo "[SUCCESS] Infrastructure provisioned."

multipass info "$VM_NAME"


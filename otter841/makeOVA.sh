#!/usr/bin/env bash
# Export a VMware Fusion VM (.vmx) to an Open Virtual Appliance (.ova) with VMware's ovftool.
# Usage: ./makeOVA.sh <vm.vmx> <output.ova>
set -euo pipefail

OVFTOOL="${OVFTOOL:-/Applications/VMware Fusion.app/Contents/Library/VMware OVF Tool/ovftool}"
VMX_FILE="${1:?usage: $0 <vm.vmx> <output.ova>}"
OVA_FILE="${2:?usage: $0 <vm.vmx> <output.ova>}"

[ -x "$OVFTOOL" ] || { echo "ovftool not found at $OVFTOOL (set OVFTOOL)"; exit 1; }
[ -f "$VMX_FILE" ] || { echo "$VMX_FILE does not exist."; exit 1; }
[ ! -e "$OVA_FILE" ] || { echo "$OVA_FILE already exists."; exit 1; }

"$OVFTOOL" --acceptAllEulas "$VMX_FILE" "$OVA_FILE"

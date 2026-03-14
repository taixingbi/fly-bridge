#!/usr/bin/env bash
# Start WireGuard tunnel. Run on 192.168.86.173.
set -e
if [[ ! -f /etc/wireguard/fly.conf ]]; then
  echo "Missing /etc/wireguard/fly.conf. Run 02-wireguard-create.sh first."
  exit 1
fi
sudo apt install -y wireguard 2>/dev/null || true
sudo wg-quick up fly
echo "WireGuard up. Check: wg"

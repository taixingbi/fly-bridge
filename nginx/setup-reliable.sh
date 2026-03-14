#!/usr/bin/env bash
# Make fly-gateway reliable: enable on boot, validate config. Run on 192.168.86.173.
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
CONF_SRC="$SCRIPT_DIR/fly-gateway.conf"
CONF_DEST="/etc/nginx/sites-enabled/fly-gateway.conf"

echo "1. Installing nginx..."
sudo apt-get update -qq
sudo apt-get install -y nginx

echo "2. Copying config..."
sudo cp "$CONF_SRC" "$CONF_DEST"

echo "3. Validating nginx config..."
sudo nginx -t

echo "4. Enabling nginx and WireGuard on boot..."
sudo systemctl enable nginx
sudo systemctl enable wg-quick@fly 2>/dev/null || echo "  (wg-quick@fly not found - run 02/03 wireguard scripts first)"

echo "5. Starting services..."
sudo systemctl restart nginx
sudo wg-quick up fly 2>/dev/null || true

echo "Done. After reboot, nginx and WireGuard will start automatically."
echo "Verify: curl http://localhost:9000/health"

#!/usr/bin/env bash
# Install Fly CLI on PC-3090 (192.168.86.173)
set -e
curl -L https://fly.io/install.sh | sh
echo "Fly CLI installed. Run: fly auth login"

#!/usr/bin/env bash
# Verify connectivity. Run from Fly machine via: fly ssh console -C "curl ..."
# Replace YOUR_IPV6 with your WireGuard IPv6 (e.g. fdaa:0:abcd:1234::2)
set -e
IPV6="${1:-fdaa:0:abcd:1234::2}"
echo "Testing http://[$IPV6]:9000/health"
curl -s "http://[$IPV6]:9000/health" | jq .
echo ""
echo "Testing vLLM: http://[$IPV6]:9000/vllm/v1/models"
curl -s "http://[$IPV6]:9000/vllm/v1/models" | head -c 200
echo ""
echo "Testing embed: http://[$IPV6]:9000/embed/v1/models"
curl -s "http://[$IPV6]:9000/embed/v1/models" | head -c 200

# nginx fly-gateway

Alternative to 3090-agent. Single port 9000, auto-start on boot.

## Reliable setup (auto-restart after reboot)

```bash
cd nginx
chmod +x setup-reliable.sh
./setup-reliable.sh
```

This will:
- Install nginx
- Copy config to `/etc/nginx/sites-enabled/`
- Enable `nginx` and `wg-quick@fly` on boot
- Validate and restart

## Manual setup

```bash
sudo cp fly-gateway.conf /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl enable nginx wg-quick@fly
sudo systemctl restart nginx
```

## Reliability features

| Feature | Purpose |
|---------|---------|
| `systemctl enable` | Auto-start after reboot |
| Upstream keepalive | Connection reuse, fewer TIME_WAIT |
| Long timeouts (600s vLLM, 300s embed) | LLM/embedding requests can run minutes |
| `proxy_buffering off` | Streaming (SSE) works correctly |
| `/health` | Simple liveness check |

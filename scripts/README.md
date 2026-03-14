# WireGuard + Fly 6PN setup

**Target machine:** 192.168.86.173 (PC-3090). Run steps 1–3 on this host.

## 1. Install Fly CLI

```bash
./01-install-fly-cli.sh
fly auth login
```

## 2. Create WireGuard peer

```bash
fly wireguard create
```

- Peer name: `pc3090`
- Region: `ewr` (or your region)

Save the config to `/etc/wireguard/fly.conf`. **Note the IPv6 address** (e.g. `fdaa:0:abcd:1234::2`).

## 3. Start WireGuard

```bash
./03-wireguard-up.sh
wg
```

## 4. Verify from Fly

SSH into a Fly machine and test:

```bash
fly ssh console -a YOUR_APP
curl "http://[fdaa:0:YOUR_IPV6::2]:9000/health"
curl "http://[fdaa:0:YOUR_IPV6::2]:9000/vllm/v1/models"
```

## 5. Start 3090-agent

On 192.168.86.173:

```bash
cd agent && uvicorn main:app --host 0.0.0.0 --port 9000
```

# fly-bridge

Bridge 192.168.86.173 (PC-3090) to Fly.io via WireGuard + 6PN. Lets Fly apps reach vLLM, embedding, and Qdrant without exposing ports to the internet.

## Architecture

```
Fly app (mcp-tool-rag)
        |
Fly 6PN (private network)
        |
WireGuard tunnel
        |
192.168.86.173 (PC-3090)
  3090-agent :9000
  ├ /vllm   → :8000  (chat/completions, models)
  ├ /embed  → :8001  (embeddings, models)
  └ /qdrant → :6333  (vector DB)
```

## Quick start

1. **On 192.168.86.173:** Install Fly CLI, create WireGuard peer, start tunnel
   - See [scripts/README.md](scripts/README.md)

2. **On 192.168.86.173:** Start 3090-agent
   ```bash
   cd agent && pip install -r requirements.txt && uvicorn main:app --host 0.0.0.0 --port 9000
   ```

3. **Set Fly secrets** (replace `YOUR_IPV6` with WireGuard IPv6)
   ```bash
   fly secrets set QDRANT_URL="http://[fdaa:0:YOUR_IPV6::2]:9000/qdrant" \
     EMBEDDING_URL="http://[fdaa:0:YOUR_IPV6::2]:9000/embed"
   ```

## Port reference

| Route   | Backend | Endpoints |
|---------|---------|-----------|
| /vllm   | :8000   | /v1/chat/completions, /v1/models |
| /embed  | :8001   | /v1/embeddings, /v1/models       |
| /qdrant | :6333   | /collections, etc.               |

## Contents

- [agent/](agent/) – 3090-agent FastAPI proxy
- [scripts/](scripts/) – WireGuard setup
- [nginx/](nginx/) – nginx alternative config
- [docs/FLY_CONFIG.md](docs/FLY_CONFIG.md) – Fly secrets and test commands

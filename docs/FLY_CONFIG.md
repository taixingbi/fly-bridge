# Fly app configuration

**Target machine:** 192.168.86.173 (PC-3090)

After WireGuard is up and 3090-agent is running, get your IPv6 from `fly wireguard create` output (e.g. `fdaa:0:abcd:1234::2`).

## mcp-tool-rag (layer-macp-rag-query-v1)

```bash
fly secrets set -a mcp-tool-rag \
  QDRANT_URL="http://[fdaa:0:YOUR_IPV6::2]:9000/qdrant" \
  EMBEDDING_URL="http://[fdaa:0:YOUR_IPV6::2]:9000/embed"
```

## Port reference (192.168.86.173)

| Service   | Direct URL                    | Via 3090-agent (port 9000)     |
|-----------|-------------------------------|--------------------------------|
| vLLM      | http://192.168.86.173:8000    | /vllm → /v1/chat/completions, /v1/models |
| Embedding | http://192.168.86.173:8001    | /embed → /v1/embeddings, /v1/models      |
| Qdrant    | http://192.168.86.173:6333    | /qdrant → /collections, etc.             |

## Test from Fly

```bash
fly ssh console -a YOUR_APP
curl "http://[fdaa:0:YOUR_IPV6::2]:9000/health"
curl "http://[fdaa:0:YOUR_IPV6::2]:9000/vllm/v1/models"
curl "http://[fdaa:0:YOUR_IPV6::2]:9000/embed/v1/models"
```

Use IPv6 in brackets: `http://[fdaa:0:xxxx::2]:9000/...`

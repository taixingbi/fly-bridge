# 3090-agent

Single-entry proxy for vLLM, embedding, and Qdrant. Run on **192.168.86.173** (PC-3090).

## Port mapping

| Route   | Backend           | Endpoints                          |
|---------|-------------------|------------------------------------|
| `/vllm` | 127.0.0.1:8000    | /v1/chat/completions, /v1/models   |
| `/embed`| 127.0.0.1:8001    | /v1/embeddings, /v1/models        |
| `/qdrant`| 127.0.0.1:6333   | /collections, etc.                |

## Run

```bash
cd agent
python -m venv .venv
source .venv/bin/activate  # or .venv\Scripts\activate on Windows
pip install -r requirements.txt
uvicorn main:app --host 0.0.0.0 --port 9000
```

## Env vars (optional)

| Var         | Default              |
|-------------|----------------------|
| AGENT_VLLM_URL  | http://127.0.0.1:8000 |
| AGENT_EMBED_URL | http://127.0.0.1:8001 |
| AGENT_QDRANT_URL| http://127.0.0.1:6333 |
| AGENT_PORT      | 9000                 |

## Test locally

```bash
curl http://localhost:9000/health
curl http://localhost:9000/vllm/v1/models
curl http://localhost:9000/embed/v1/models
```

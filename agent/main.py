"""3090-agent: single-entry proxy for vLLM, embedding, Qdrant. Bind 0.0.0.0 for WireGuard reachability."""
from __future__ import annotations

import logging
from contextlib import asynccontextmanager

import httpx
from fastapi import FastAPI, Request
from fastapi.responses import StreamingResponse, Response

from config import settings

logging.basicConfig(level=logging.INFO, format="%(message)s")
logger = logging.getLogger("3090-agent")

# Route prefix -> backend base URL
ROUTES = {
    "/vllm": settings.vllm_url.rstrip("/"),
    "/embed": settings.embed_url.rstrip("/"),
    "/qdrant": settings.qdrant_url.rstrip("/"),
}


async def proxy_request(prefix: str, backend_base: str, path: str, request: Request) -> Response:
    """Forward request to backend, stripping prefix from path."""
    backend_path = path[len(prefix) :] or "/"
    url = f"{backend_base}{backend_path}"
    if request.url.query:
        url = f"{url}?{request.url.query}"

    headers = {k: v for k, v in request.headers.raw if k.lower() not in (b"host", b"connection")}
    body = await request.body()

    async with httpx.AsyncClient(timeout=60.0) as client:
        resp = await client.request(
            method=request.method,
            url=url,
            headers=headers,
            content=body,
        )

    content_type = (resp.headers.get("content-type") or "").lower()
    if "text/event-stream" in content_type or "stream" in content_type:
        return StreamingResponse(
            resp.aiter_bytes(),
            status_code=resp.status_code,
            headers=dict(resp.headers),
        )
    return Response(
        content=resp.content,
        status_code=resp.status_code,
        headers=dict(resp.headers),
    )


@asynccontextmanager
async def lifespan(app: FastAPI):
    yield


app = FastAPI(title="3090-agent", version="0.1.0", lifespan=lifespan)


@app.get("/health")
async def health():
    """Health check."""
    return {"status": "ok", "host": "192.168.86.173"}


# Mount proxy routes
for prefix, backend_base in ROUTES.items():

    @app.api_route(f"{prefix}/{{path:path}}", methods=["GET", "POST", "PUT", "DELETE", "PATCH", "OPTIONS"])
    async def _proxy(path: str, request: Request, _prefix=prefix, _backend=backend_base):
        full_path = f"/{path}" if path else "/"
        return await proxy_request(_prefix, _backend, _prefix + full_path, request)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host="0.0.0.0", port=settings.port, reload=True)

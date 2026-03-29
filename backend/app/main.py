from fastapi import FastAPI, HTTPException

from .models import Cluster, NodeHealth
from .storage import clusters, node_health

app = FastAPI(
    title="XUI DNS Recursivo API",
    description="API inicial para operação de DNS recursivo em provedores de internet",
    version="0.1.0",
)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/api/v1/clusters", response_model=list[Cluster])
def list_clusters() -> list[Cluster]:
    return list(clusters.values())


@app.get("/api/v1/nodes/{node_id}/health", response_model=NodeHealth)
def get_node_health(node_id: str) -> NodeHealth:
    node = node_health.get(node_id)
    if not node:
        raise HTTPException(status_code=404, detail="Nó não encontrado")
    return node


@app.post("/api/v1/nodes/{node_id}/drain", response_model=NodeHealth)
def drain_node(node_id: str) -> NodeHealth:
    node = node_health.get(node_id)
    if not node:
        raise HTTPException(status_code=404, detail="Nó não encontrado")

    node.drained = True
    node_health[node_id] = node
    return node


@app.post("/api/v1/nodes/{node_id}/undrain", response_model=NodeHealth)
def undrain_node(node_id: str) -> NodeHealth:
    node = node_health.get(node_id)
    if not node:
        raise HTTPException(status_code=404, detail="Nó não encontrado")

    node.drained = False
    node_health[node_id] = node
    return node

from pydantic import BaseModel, Field


class Cluster(BaseModel):
    id: str = Field(..., description="Identificador único do cluster")
    name: str = Field(..., description="Nome amigável do cluster")
    pop: str = Field(..., description="Ponto de presença")
    software: str = Field(..., description="Software DNS recursivo")
    enabled: bool = Field(default=True, description="Se o cluster está ativo")


class NodeHealth(BaseModel):
    node_id: str
    cluster_id: str
    qps: float
    latency_p95_ms: float
    servfail_rate: float
    cache_hit_ratio: float
    drained: bool = False

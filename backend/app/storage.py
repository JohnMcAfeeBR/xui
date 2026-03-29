from typing import Dict

from .models import Cluster, NodeHealth


clusters: Dict[str, Cluster] = {
    "cluster-sp-1": Cluster(
        id="cluster-sp-1",
        name="Recursor São Paulo 1",
        pop="SAO-1",
        software="unbound",
        enabled=True,
    ),
    "cluster-rj-1": Cluster(
        id="cluster-rj-1",
        name="Recursor Rio 1",
        pop="RIO-1",
        software="powerdns-recursor",
        enabled=True,
    ),
}

node_health: Dict[str, NodeHealth] = {
    "node-sp-01": NodeHealth(
        node_id="node-sp-01",
        cluster_id="cluster-sp-1",
        qps=12850.0,
        latency_p95_ms=18.4,
        servfail_rate=0.004,
        cache_hit_ratio=0.86,
        drained=False,
    )
}

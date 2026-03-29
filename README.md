# xui

Painel de gestão para DNS recursivo voltado a provedores de internet (ISP).

## Status

O projeto agora possui um **backend inicial funcional** com API FastAPI para:

- listar clusters;
- consultar saúde de nós;
- drenar e remover drenagem de nós;
- endpoint de health-check.

## Estrutura

- `backend/app/main.py`: rotas da API.
- `backend/app/models.py`: modelos de domínio (cluster e saúde de nó).
- `backend/app/storage.py`: dados em memória para bootstrap.
- `backend/tests/test_api.py`: testes do MVP da API.
- `docs/painel-dns-recursivo.md`: documento de planejamento técnico.

## Executando localmente

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

A API ficará disponível em `http://127.0.0.1:8000`.

## Testes

```bash
cd backend
pytest -q
```

## Próximos passos

1. Persistência real (PostgreSQL + migrações).
2. Autenticação (OIDC) e RBAC.
3. Coleta de métricas de recursors reais (Prometheus).
4. Front-end operacional para NOC/SRE.


## Decisões de arquitetura

- Comparativo de stack: `docs/decisao-stack-py-vs-php.md`.

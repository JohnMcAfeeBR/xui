# Planejamento — Painel de DNS Recursivo para ISP

## 1) Visão do produto

O painel deve centralizar operação de DNS recursivo em ambiente de provedor:

- inventário de recursors por região/POP;
- visibilidade em tempo real da qualidade de resolução;
- workflows operacionais para incidentes;
- histórico para compliance e pós-mortem.

## 2) Arquitetura sugerida

### Componentes

- **UI Web**: dashboard e telas de operação.
- **API de Controle**: autenticação, RBAC e endpoints operacionais.
- **Coletor de Métricas**: ingestão de Prometheus/OpenTelemetry.
- **Motor de Alertas**: regras + notificações (e-mail, Slack, webhook).
- **Job Runner**: execução de ações remotas idempotentes nos nós.
- **Banco**: configuração, usuários, auditoria e estados.

### Fluxo de dados

1. Nós DNS exportam métricas e logs.
2. Coletor agrega e normaliza em séries temporais.
3. API serve dados para UI e habilita ações controladas.
4. Cada ação gera evento de auditoria com usuário, timestamp e diff.

## 3) Funcionalidades do MVP

### 3.1 Inventário e topologia

- Cadastro de POPs, clusters e instâncias.
- Metadados: ASN, bloco IP, capacidade estimada, versão de software.

### 3.2 Saúde e performance

- QPS por nó/cluster/POP.
- p50/p95/p99 de latência.
- taxa de erro (SERVFAIL, REFUSED, timeout).
- cache hit ratio e uso de memória.

### 3.3 Operação segura

- entrar/sair de rotação (drain/undrain).
- reload de configuração com validação prévia.
- execução com confirmação em duas etapas para ações críticas.

### 3.4 Alertas e incidentes

- regras por métrica e severidade.
- deduplicação/silenciamento.
- timeline de incidentes com anotações do NOC.

### 3.5 Segurança e governança

- SSO/OIDC + MFA.
- RBAC por equipe e escopo (somente leitura, operação, admin).
- trilha de auditoria imutável para alterações.

## 4) Modelo de dados (mínimo)

- `users`, `roles`, `role_bindings`
- `pops`, `clusters`, `nodes`
- `metrics_snapshots` (ou integração com TSDB externa)
- `alerts`, `alert_events`, `silences`
- `operations`, `operation_runs`, `audit_logs`

## 5) API inicial (exemplo)

- `GET /api/v1/clusters`
- `GET /api/v1/nodes/{id}/health`
- `POST /api/v1/nodes/{id}/drain`
- `POST /api/v1/nodes/{id}/reload`
- `GET /api/v1/alerts`
- `POST /api/v1/alerts`

## 6) Roadmap sugerido

### Fase 1 (2–4 semanas)

- autenticação + RBAC básico
- inventário de ativos
- dashboard com métricas essenciais

### Fase 2 (4–8 semanas)

- alertas com integrações
- operação remota segura (drain/reload)
- trilha de auditoria completa

### Fase 3 (8–12 semanas)

- detecção de anomalias
- relatórios executivos de SLA
- capacidade preditiva por POP

## 7) Critérios de sucesso

- redução de MTTR em incidentes DNS.
- melhora de taxa de acerto de cache.
- redução de mudanças manuais fora de processo.
- rastreabilidade 100% das ações operacionais.

# Decisão de stack: Python vs PHP para o painel DNS recursivo

## Resumo executivo

Para este projeto, **Python é a melhor escolha inicial**.

Motivos principais:

1. backend já iniciado em FastAPI;
2. ecossistema forte para observabilidade, automação e integrações de infraestrutura;
3. produtividade alta para APIs e tarefas assíncronas operacionais (NOC/SRE).

## Comparativo objetivo

### Python (recomendado)

**Pontos fortes**

- FastAPI oferece excelente produtividade para APIs tipadas e documentação automática.
- Integração natural com ferramentas de infraestrutura (Prometheus, automação, collectors).
- Biblioteca madura para processamento de dados e detecção de anomalias (fases futuras).
- Curva favorável para times que misturam backend + operações.

**Pontos de atenção**

- necessidade de disciplina com ambiente virtual e dependências;
- tuning de performance quando houver carga muito alta (normalmente resolvido com arquitetura).

### PHP (alternativa viável)

**Pontos fortes**

- excelente produtividade em aplicações CRUD/web, especialmente com Laravel;
- hospedagem simples e ecossistema amplamente conhecido por times web tradicionais.

**Pontos de atenção para este caso**

- para workloads de observabilidade e automação operacional contínua, normalmente exige mais componentes externos;
- pode aumentar fricção caso a equipe já esteja orientada a tooling de SRE em Python.

## Recomendação prática

- **Manter Python no backend** do painel de DNS recursivo.
- Se houver requisito corporativo forte para PHP (time legado, padrões internos), considerar:
  - UI em PHP/Laravel;
  - serviços operacionais e de coleta em Python;
  - comunicação via API/eventos.

## Regra simples de decisão

Escolha **Python** se a prioridade é operação de infraestrutura + observabilidade + evolução para automação inteligente.
Escolha **PHP** se a prioridade é portal web corporativo tradicional com equipe predominantemente PHP.

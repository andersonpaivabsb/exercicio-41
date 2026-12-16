# Exercício 4.1 — API REST de uma aplicação de TODO list

**Nome completo:** Anderson Paiva
**Módulo 3 — Construindo interfaces (Aula 6: APIs REST)**

API REST mínima de uma lista de tarefas (`todo items`), com armazenamento em memória, expondo os verbos HTTP centrais do exercício: `POST`, `GET` e `PUT`. A API roda em `http://localhost:8000` e cumpre o contrato verificado pelo autograder.

O marcador `.autograde-exercise` contém `4.1`.

## Estrutura do repositório

```text
seu-repo/
├── app/
│   ├── __init__.py
│   └── main.py            # implementação da API (FastAPI)
├── requirements.txt       # fastapi e uvicorn
├── README.md
└── .autograde-exercise    # conteúdo: 4.1
```

## Contrato da API

Recurso tarefa:

```json
{ "id": 1, "titulo": "estudar APIs", "concluida": false }
```

| Método | Rota | Corpo de entrada | Resposta |
|---|---|---|---|
| GET | `/health` | — | `200 {"status":"ok"}` |
| POST | `/tarefas` | `{"titulo": "<str>"}` | `201 {"id":<int>,"titulo":"<str>","concluida":false}` |
| GET | `/tarefas/{id}` | — | `200` a tarefa; `404` se não existe |
| GET | `/tarefas` | — | `200 [ ...tarefas... ]` |
| PUT | `/tarefas/{id}` | `{"titulo": "<str>", "concluida": <bool>}` | `200` a tarefa atualizada; `404` se não existe |

Regras:

- `id` autoincrementa começando em `1` (o store em memória começa vazio; zera ao reiniciar).
- `concluida` começa `false` no `POST`.
- O `PUT` substitui `titulo` e `concluida` e devolve a tarefa atualizada.
- Os nomes dos campos são exatamente `id`, `titulo` e `concluida` (sem acento, minúsculos).

Exemplos de `404`:

```json
{"detail": "Tarefa nao encontrada"}
```

## Como rodar localmente

Dentro do repositório:

```bash
pip install -r requirements.txt
uvicorn app.main:app --port 8000
```

Deixe o terminal rodando. Em outro terminal:

```bash
curl -s http://localhost:8000/health
curl -s -X POST http://localhost:8000/tarefas \
  -H "Content-Type: application/json" -d '{"titulo":"estudar APIs"}'
curl -s http://localhost:8000/tarefas/1
curl -s http://localhost:8000/tarefas
curl -s -X PUT http://localhost:8000/tarefas/1 \
  -H "Content-Type: application/json" \
  -d '{"titulo":"estudar APIs REST","concluida":true}'
```

## Decisões de implementação

- **FastAPI + Uvicorn**: framework e servidor listados em `requirements.txt`.
- **Store em memória**: `dict[int, dict]` com `_proximo_id` iniciando em `1`; reiniciar o processo limpa o estado, garantindo que o primeiro `POST` crie a tarefa de `id=1`.
- **Validação**: os modelos Pydantic `TarefaIn` e `TarefaUpdate` garantem que `concluida` seja booleano JSON (`true`/`false`), e não string.
- **404**: `GET` e `PUT` em `/tarefas/{id}` levantam `HTTPException(404)` quando o `id` não existe.
- **Contrato, não implementação**: a interface HTTP padronizada permite que qualquer cliente — o autograder e, no Exercício 4.2, um MCP server — consuma a API sem conhecer seus detalhes internos.

## Fluxo de entrega

- Desenvolvimento incremental em commits pequenos na branch `feat/api-rest-tarefas`.
- Pull Request descritivo: `feat: API REST de tarefas com POST/GET/PUT`.
- Validação real com a API no ar e store limpo: `autograde validar 4.1`.

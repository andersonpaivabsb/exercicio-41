from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# Store em memoria. Zera quando o processo reinicia.
_tarefas: dict[int, dict] = {}
_proximo_id = 1


class TarefaIn(BaseModel):
    titulo: str


class TarefaUpdate(BaseModel):
    titulo: str
    concluida: bool


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/tarefas", status_code=201)
def criar(tarefa: TarefaIn):
    global _proximo_id
    nova = {"id": _proximo_id, "titulo": tarefa.titulo, "concluida": False}
    _tarefas[_proximo_id] = nova
    _proximo_id += 1
    return nova


@app.get("/tarefas")
def listar():
    return list(_tarefas.values())


@app.get("/tarefas/{id}")
def obter(id: int):
    tarefa = _tarefas.get(id)
    if tarefa is None:
        raise HTTPException(status_code=404, detail="Tarefa nao encontrada")
    return tarefa


@app.put("/tarefas/{id}")
def atualizar(id: int, dados: TarefaUpdate):
    tarefa = _tarefas.get(id)
    if tarefa is None:
        raise HTTPException(status_code=404, detail="Tarefa nao encontrada")
    tarefa["titulo"] = dados.titulo
    tarefa["concluida"] = dados.concluida
    return tarefa

"""Salva e carrega tarefas em um arquivo JSON."""

import json
from pathlib import Path

from tarefas.modelos import Tarefa


class Armazenamento:
    def __init__(self, caminho: str | Path):
        self.caminho = Path(caminho)

    def carregar(self) -> list[Tarefa]:
        if not self.caminho.exists():
            return []
        dados = json.loads(self.caminho.read_text(encoding="utf-8"))
        return [Tarefa.de_dict(item) for item in dados]

    def salvar(self, tarefas: list[Tarefa]) -> None:
        self.caminho.parent.mkdir(parents=True, exist_ok=True)
        conteudo = json.dumps([t.para_dict() for t in tarefas], ensure_ascii=False, indent=2)
        self.caminho.write_text(conteudo, encoding="utf-8")

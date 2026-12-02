"""Regras de negócio: criar, concluir, filtrar e ordenar tarefas."""

from datetime import date

from tarefas.armazenamento import Armazenamento
from tarefas.modelos import Prioridade, Tarefa


class GerenciadorDeTarefas:
    def __init__(self, armazenamento: Armazenamento):
        self.armazenamento = armazenamento
        self.tarefas: list[Tarefa] = armazenamento.carregar()

    def _proximo_id(self) -> int:
        return max((t.id for t in self.tarefas), default=0) + 1

    def _buscar(self, tarefa_id: int) -> Tarefa:
        for tarefa in self.tarefas:
            if tarefa.id == tarefa_id:
                return tarefa
        raise KeyError(f"Tarefa {tarefa_id} não encontrada")

    def adicionar(
        self,
        titulo: str,
        prioridade: Prioridade = Prioridade.MEDIA,
        prazo: date | None = None,
        etiquetas: list[str] | None = None,
    ) -> Tarefa:
        if not titulo.strip():
            raise ValueError("O título não pode ser vazio")
        tarefa = Tarefa(self._proximo_id(), titulo.strip(), prioridade, prazo, etiquetas=etiquetas or [])
        self.tarefas.append(tarefa)
        self.armazenamento.salvar(self.tarefas)
        return tarefa

    def concluir(self, tarefa_id: int) -> Tarefa:
        tarefa = self._buscar(tarefa_id)
        tarefa.concluir()
        self.armazenamento.salvar(self.tarefas)
        return tarefa

    def remover(self, tarefa_id: int) -> None:
        self.tarefas.remove(self._buscar(tarefa_id))
        self.armazenamento.salvar(self.tarefas)

    def pendentes(self) -> list[Tarefa]:
        return ordenar(t for t in self.tarefas if not t.concluida)

    def atrasadas(self, hoje: date) -> list[Tarefa]:
        return ordenar(t for t in self.tarefas if t.atrasada(hoje))

    def por_etiqueta(self, etiqueta: str) -> list[Tarefa]:
        return ordenar(t for t in self.tarefas if etiqueta in t.etiquetas)


def ordenar(tarefas) -> list[Tarefa]:
    """Prioridade mais alta primeiro; depois o prazo mais próximo; sem prazo por último."""
    return sorted(tarefas, key=lambda t: (-t.prioridade.value, t.prazo or date.max, t.id))

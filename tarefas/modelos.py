"""Modelos de dados do gerenciador de tarefas."""

from dataclasses import dataclass, field
from datetime import date
from enum import Enum


class Prioridade(Enum):
    BAIXA = 1
    MEDIA = 2
    ALTA = 3

    @classmethod
    def de_texto(cls, texto: str) -> "Prioridade":
        mapa = {"baixa": cls.BAIXA, "media": cls.MEDIA, "média": cls.MEDIA, "alta": cls.ALTA}
        try:
            return mapa[texto.strip().lower()]
        except KeyError:
            raise ValueError(f"Prioridade inválida: {texto!r}") from None


@dataclass
class Tarefa:
    id: int
    titulo: str
    prioridade: Prioridade = Prioridade.MEDIA
    prazo: date | None = None
    concluida: bool = False
    etiquetas: list[str] = field(default_factory=list)

    def concluir(self) -> None:
        self.concluida = True

    def atrasada(self, hoje: date) -> bool:
        return not self.concluida and self.prazo is not None and self.prazo < hoje

    def para_dict(self) -> dict:
        return {
            "id": self.id,
            "titulo": self.titulo,
            "prioridade": self.prioridade.name,
            "prazo": self.prazo.isoformat() if self.prazo else None,
            "concluida": self.concluida,
            "etiquetas": list(self.etiquetas),
        }

    @classmethod
    def de_dict(cls, dados: dict) -> "Tarefa":
        prazo = dados.get("prazo")
        return cls(
            id=dados["id"],
            titulo=dados["titulo"],
            prioridade=Prioridade[dados.get("prioridade", "MEDIA")],
            prazo=date.fromisoformat(prazo) if prazo else None,
            concluida=dados.get("concluida", False),
            etiquetas=list(dados.get("etiquetas", [])),
        )

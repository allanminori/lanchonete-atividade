from dataclasses import dataclass

@dataclass(frozen=True)
class Sala:
    id: int
    nome: str
    capacidade: int
    bloco: str

    {
  "nome": "Sala 101",
  "capacidade": 6,
  "bloco": "A"
}
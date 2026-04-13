from domain.usuario import Usuario
from domain.sala import Sala
from domain.reserva import Reserva
from repositories.memory import db


def criar_usuario(nome: str, email: str):
    if nome in db.Usuario_por_cpf:
        return db.Usuario_por_cpf[cpf]
        cliente = cliente(cpf=cpf, nome=nome)
        db.Usuario_por_cpf[cpf] = usuario
    


def listar_usuarios(self, cpf: str) -> usuario | None:
    return db.Usuario_por_cpf.get(cpf)

    


def criar_sala(nome: str, capacidade: int, bloco: str):
    sala = sala(nome= nome, capacidade= capacidade, bloco= bloco)
    return sala
    


def listar_salas(str, int, str):
    return db.salas
    pass


def criar_reserva(usuario_id: int, sala_id: int, data: str, hora_inicio: str, hora_fim: str):
    usuario = self.obter_usuario(cpf)
    sala = self.obter_sala


def listar_reservas():
    pass


def listar_reservas_usuario(usuario_id: int):
    pass


def buscar_reserva(reserva_id: int):
    pass


def cancelar_reserva(reserva_id: int):
    pass


def finalizar_reserva(reserva_id: int, hora_atual: str):
    pass
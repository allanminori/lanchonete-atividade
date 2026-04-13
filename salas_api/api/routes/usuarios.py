from fastapi import APIRouter
from schemas.usuario import UsuarioCreate, UsuarioOut
from services.reserva_service import services

router = APIRouter(prefix="/usuarios", tags=["Usuários"])


@router.post("", response_model=UsuarioOut)
def criar_usuario_route(data: UsuarioCreate):
    usuario = service.criar_usario(payload.cpf, payload.nome)
    return UsuarioOut(cpf=usuario.cpf, nome=usuario.nome)
    pass


@router.get("/{cpf}, response_model=UsuarioOut")
def listar_usuarios_route(cpf:str):
    usuario = service.obter_usuario(cpf)
    if not usuario:
        raise HTTPException(
            status_code=404,
            detail ="Usuario não encontrado"
        )
        return UsuarioOut(cpf=Usuario.cpf, nome=usuario.nome)
    pass
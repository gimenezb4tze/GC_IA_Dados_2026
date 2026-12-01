
from typing import Optional
from contextlib import asynccontextmanager
from sqlmodel import SQLModel, Field, create_engine, select, Session
from fastapi import Depends, FastAPI, HTTPException, Response

# modelos
class PersonagemBase(SQLModel):
    nome: str
    casa: str
    titulo: Optional[str] = None
    idade: Optional[int] = Field(default=None, ge=0)
    vivo: bool = True


# aqui é definido o id
class Personagem(PersonagemBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)


# aqui é onde realmente acontece a criação do personagem com os dados do cliente
class PersonagemCreate(PersonagemBase):
    pass


# conexao com o BD
engine = create_engine(
    "sqlite:///westeros.db",
    connect_args={"check_same_thread": False},
)


# função que abre uma sessao que é fechada no final
def get_session():
    with Session(engine) as session:
        yield session


# criação do app e tabelas
@asynccontextmanager
async def lifespan(app: FastAPI):
    SQLModel.metadata.create_all(engine)
    yield


app = FastAPI(title="Registro de Westeros", lifespan=lifespan)


# CRUD

# criar
@app.post("/personagens", response_model=Personagem, status_code=201)
def criar_personagem(
    dados: PersonagemCreate, session: Session = Depends(get_session)
):
    personagem = Personagem.model_validate(dados)
    session.add(personagem)
    session.commit()
    session.refresh(personagem)
    return personagem


# ler
@app.get("/personagens", response_model=list[Personagem])
def listar_personagens(
    casa: Optional[str] = None, session: Session = Depends(get_session)
):
    consulta = select(Personagem)

    if casa:
        consulta = consulta.where(Personagem.casa == casa)

    return session.exec(consulta).all()


# busca por id
@app.get("/personagens/{id}", response_model=Personagem)
def buscar_personagem(id: int, session: Session = Depends(get_session)):
    personagem = session.get(Personagem, id)

    if not personagem:
        raise HTTPException(status_code=404, detail="Personagem não encontrado")

    return personagem


# atualizar
@app.put("/personagens/{id}", response_model=Personagem)
def atualizar_personagem(
    id: int, dados: PersonagemCreate, session: Session = Depends(get_session)
):
    personagem = session.get(Personagem, id)

    if not personagem:
        raise HTTPException(status_code=404, detail="Personagem não encontrado")

    personagem.sqlmodel_update(dados.model_dump())
    session.add(personagem)
    session.commit()
    session.refresh(personagem)

    return personagem


# excluir
@app.delete("/personagens/{id}", status_code=204)
def remover_personagem(id: int, session: Session = Depends(get_session)):
    personagem = session.get(Personagem, id)

    if not personagem:
        raise HTTPException(status_code=404, detail="Personagem não encontrado")

    session.delete(personagem)
    session.commit()

    return Response(status_code=204)

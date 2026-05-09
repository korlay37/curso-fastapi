from typing import Annotated
from fastapi import Depends, FastAPI
from sqlmodel import Field, SQLModel, create_engine, Session
from contextlib import asynccontextmanager

# Modelo Base
class HeroBase(SQLModel):
    name: str = Field(index=True)
    age: int | None = Field(default=None, index=True)

# Modelo Base de Datos
class Hero(HeroBase, table=True):
    id: int | None = Field(default=None, primary_key=True)
    secret_name: str

# Modelo Publico (respuestas API)
class HeroPublic(HeroBase):
    id: int

# Modelo para Crear
class HeroCreate(HeroBase):
    secret_name: str

# Modelo para Updates
class HeroUpdate(SQLModel):
    name: str | None = None
    age: int | None = None
    secret_name: str | None = None


sqlite_file_name = "database.db"
sqlite_url = f"sqlite:///{sqlite_file_name}"

engine = create_engine(
    sqlite_url,
    connect_args={"check_same_thread": False}
)

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)

# Crear sesion y dependencia
def get_session():
    with Session(engine) as session:
        yield session

SessionDep = Annotated[Session, Depends(get_session)]

# Lifespan Events
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Codigo que ejecutara antes
    create_db_and_tables()
    yield
    # Codigo que ejecutara despues

app = FastAPI(lifespan=lifespan)
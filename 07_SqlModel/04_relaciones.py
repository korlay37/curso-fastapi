from typing import Annotated
from fastapi import Depends, FastAPI, Query, HTTPException
from sqlmodel import Field, SQLModel, create_engine, Session, select, Relationship
from contextlib import asynccontextmanager

# Modelo Base
class TeamBase(SQLModel):
    name: str = Field(index=True)
    headquarters: str

class HeroBase(SQLModel):
    name: str = Field(index=True)
    age: int | None = Field(default=None, index=True)

# Modelo Base de Datos
class Team(TeamBase, table=True):
    id: int | None = Field(default=None, primary_key=True)
    heroes: list["Hero"] = Relationship(back_populates="team")

class Hero(HeroBase, table=True):
    id: int | None = Field(default=None, primary_key=True)
    secret_name: str
    team_id: int | None = Field(default=None, foreign_key="team.id")
    team: Team | None = Relationship(back_populates="heroes")

# Modelo Publico (respuestas API)
class TeamPublic(TeamBase):
    id: int

class HeroPublic(HeroBase):
    id: int
    team_id: int | None = None

# Modelo para Crear
class TeamCreate(TeamBase):
    pass

class HeroCreate(HeroBase):
    team_id: int | None = None
    secret_name: str

# Modelo para Updates
class TeamUpdate(SQLModel):
    name: str | None = None
    headquarters: str | None = None

class HeroUpdate(SQLModel):
    name: str | None = None
    age: int | None = None
    secret_name: str | None = None
    team_id: int | None = None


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

# CRUD
# Get Heroes
@app.get("/heroes/", response_model=list[HeroPublic])
def get_heroes(
    session: SessionDep,
    offset: int = 0,
    limit: Annotated[int, Query(le=100)] = 100
):
    heroes = session.exec(select(Hero).offset(offset).limit(limit)).all()
    return heroes

# Get Heroe by ID
@app.get("/heroes/{hero_id}", response_model=HeroPublic)
def get_hero(hero_id: int, session: SessionDep):
    hero = session.get(Hero, hero_id)
    if not hero:
        raise HTTPException(status_code=404, detail="Hero not found")
    return hero

# Post Crear heroe
@app.post("/heroes/", response_model=HeroPublic)
def create_hero(hero: HeroCreate, session: SessionDep):
    db_hero = Hero.model_validate(hero)
    session.add(db_hero)
    session.commit()
    session.refresh(db_hero)
    return db_hero

# Patch Actualizar hero
@app.patch("/heroes/{hero_id}", response_model=HeroPublic)
def update_hero(hero_id: int, hero: HeroUpdate, session: SessionDep):
    hero_db =session.get(Hero, hero_id)
    if not hero_db:
        raise HTTPException(status_code=404, detail="Hero not found")
    hero_data = hero.model_dump(exclude_unset=True)
    hero_db.sqlmodel_update(hero_data)
    session.add(hero_db)
    session.commit()
    session.refresh(hero_db)
    return hero_db

# Delete Hero
@app.delete("/heroes/{hero_id}")
def delete_hero(hero_id: int, session: SessionDep):
    hero = session.get(Hero, hero_id)
    if not hero:
        raise HTTPException(status_code=404, detail="Hero not found")
    session.delete(hero)
    session.commit()
    return {"ok": True}

# Teams
# -------------------
# Crear team
@app.post("/teams/", response_model=TeamPublic)
def create_team(team: TeamCreate, session: SessionDep):
    db_team = Team.model_validate(team)
    session.add(db_team)
    session.commit()
    session.refresh(db_team)
    return db_team

# Get team by id
@app.get("/teams/{team_id}", response_model=TeamPublic)
def get_team(team_id: int, session: SessionDep):
    team = session.get(Team, team_id)
    if not team:
        raise HTTPException(status_code=404, detail="Team not found")
    return team

# Delete team
@app.delete("/teams/{team_id}")
def delete_team(team_id: int, session: SessionDep):
    team = session.get(Team, team_id)
    if not team:
        raise HTTPException(status_code=404, detail="Team not found")
    # Opcion 1 team_id = None en todos los heroes 
    for hero in team.heroes:
        hero.team_id = None
        hero.team = None
    # Opcion 2 Borrar todos los heroes del equipo
    # for hero in team.heroes:
    #     session.delete(hero)
    session.delete(team)
    session.commit()
    return {"message": f"Team {team.name} deleted!"}
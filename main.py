from typing import Optional
from sqlmodel import Field, Session, SQLModel, create_engine, select

# 1. Define Model
class Game(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str
    genre: str
    rating: Optional[float] = None

# Setup SQLite Database
sqlite_url = "sqlite:///practice.db"
engine = create_engine(sqlite_url, echo=True)

# CRUD Functions
def run_practice():
    # Setup tables
    SQLModel.metadata.create_all(engine)

    # -- CREATE --
    print("# -- Testing CREATE --")
    with Session(engine) as session:
        new_game = Game(title="Candy Crush", genre="Logic", rating=7)
        session.add(new_game)
        session.commit()
        session.refresh(new_game)
        game_id = new_game.id
        print(f"Created Game ID: {game_id}")
    
    # -- READ --
    print("# -- Testing READ --")
    with Session(engine) as session:
        statement = select(Game).where(Game.id == game_id)
        game = session.exec(statement).first()
        print(f"Fetched Game: {game.title} ({game.genre})")
    
    # -- UPDATE --
    print("\n --- TESTING DELETE ---")
    with Session(engine) as session:
        statement = select(Game).where(Game.id == game_id)
        game = session.exec(statement).first()
        if game:
            session.delete(game)
            session.commit()
            print("Game deleted Successfully.")
        
if __name__ == "__main__":
    run_practice()
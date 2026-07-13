from sqlmodel import Field, SQLModel, Session, create_engine, select

class Hero(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str
    secret_name: str
    age: int | None = None

hero1 = Hero(name="Deadpond", secret_name="Dive Wilson")
hero2 = Hero(name="Spider-boy", secret_name="pedro")
hero3 = Hero(name="Tommy Shelby", secret_name="Irish", age = 49)

# hero1.name = 'Charles'
# print(f"{hero1.name} has the secret name - {hero1.secret_name}")

engine = create_engine("sqlite:///database.db")
SQLModel.metadata.create_all(engine)

with Session(engine) as session:
    session.add(hero1)
    session.add(hero2)
    session.add(hero3)
    session.commit()

with Session(engine) as session:
    statement = select(Hero).where(Hero.secret_name == "pedro")
    hero = session.exec(statement).first()
    print(hero)

with Session(engine) as session:
    user_id = input("Type the user ID: ")
    hero = select(Hero).where(Hero.name == user_id).first()
    print(hero)

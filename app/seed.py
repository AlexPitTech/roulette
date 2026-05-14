from sqlalchemy.orm import Session

from app.container import SessionLocal
from app.models import Category, Item

def seed():
    db: Session = SessionLocal()

    if db.query(Category).count() > 0:
        db.close()
        return

    games = Category(name="Игры")
    movies = Category(name="Фильмы")

    db.add_all([games, movies])

    db.flush()

    db.add_all(
        [
            # games
            Item(
                name="Super Mario",
                img="./storage/img/27112d0b2d72ed8174fdfd9fe980d959.png",
                category_id=games.id,
            ),
            Item(
                name="Mortal kombat",
                img="./storage/img/Mortal_Kombat_3.png",
                category_id=games.id,
            ),
            Item(
                name="Dune",
                img="./storage/img/Dune_2.png",
                category_id=games.id,
            ),
            Item(
                name="RoboCop",
                img="./storage/img/robocop.webp",
                category_id=games.id,
            ),
            Item(
                name="Teenage Mutant Ninja Turtles",
                img="./storage/img/41g-39o5a5L.jpg",
                category_id=games.id,
            ),

            # films
            Item(
                name="Матрица",
                img="./storage/img/f8f568c8b4acd29deda2402222b2cf75.jpg.webp",
                category_id=movies.id,
            ),
            Item(
                name="Криминальное чтиво",
                img="./storage/img/f8f568c8b4acd29deda2402222b2cf75.jpg.webp",
                category_id=movies.id,
            ),
            Item(
                name="Терминатор",
                img="./storage/img/f8f568c8b4acd29deda2402222b2cf75.jpg.webp",
                category_id=movies.id,
            ),
            Item(
                name="Крепкий орешек",
                img="./storage/img/f8f568c8b4acd29deda2402222b2cf75.jpg.webp",
                category_id=movies.id,
            ),
        ]
    )

    db.commit()
    db.close()
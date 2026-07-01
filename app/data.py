from schema import Author, Article

authors = [
    Author(
        first_name="John",
        last_name="Doe",
        publish_house="Tech Books",
        phone_number="123456789",
        age=40,
    ),
    Author(
        first_name="Jane",
        last_name="Smith",
        publish_house="AI Publications",
        phone_number="987654321",
        age=35,
    ),
]

articles = [
    Article(
        author=[authors[0],authors[1]],
        title="Learning GraphQL",
        name="Learning GraphQL",
        publishing_date="2026-07-01",
        content="GraphQL is a query language for APIs.",
    ),
    Article(
        author=[authors[1]],
        title="FastAPI with Strawberry",
        name="FastAPI with Strawberry",
        publishing_date="2026-06-20",
        content="Building GraphQL APIs using FastAPI.",
    ),
]
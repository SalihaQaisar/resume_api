import strawberry

from data import authors, articles
from schema import Author, Article


@strawberry.type
class Query:

    @strawberry.field
    def authors(self) -> list[Author]:
        return authors

    @strawberry.field
    def articles(self) -> list[Article]:
        return articles
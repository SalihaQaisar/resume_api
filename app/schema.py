import strawberry
from datetime import date
from typing import List


@strawberry.type
class Author:

    first_name: str
    last_name: str
    publish_house: str
    phone_number: str
    age: int

    @strawberry.field
    def full_name(self) -> str:
        return f"{self.first_name} {self.last_name}"


@strawberry.type
class Article:
   
    @strawberry.field
    def author_description(self) -> str:
        names = ", ".join(author.full_name() for author in self.author)
        return f"By renowned authors {names}"

    author: List[Author] 
    title: str = strawberry.field(deprecation_reason="Use name instead.")
    name :str
    publishing_date: date
    content: str

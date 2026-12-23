from pydantic import BaseModel, ConfigDict, Field

class AuthorSummary(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str


class CategorySummary(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str

class BookCreate(BaseModel):
    isbn: str = Field(min_length=10,max_length=20)
    title: str = Field(min_length=1,max_length=255)
    author_id: int
    category_id: int
    total_copies: int = Field(ge=0)
    published_year: int | None = None

class BookResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    isbn: str
    title: str
    author_id: int
    category_id: int
    author: AuthorSummary
    category: CategorySummary
    total_copies: int
    available_copies: int
    published_year: int | None

class BookListResponse(BaseModel):
    items: list[BookResponse]
    total: int
    page: int
    size: int

class BookUpdate(BaseModel):
    isbn: str | None = Field(default=None,min_length=10,max_length=20)
    title: str | None = Field(default=None,min_length=1,max_length=255)
    author_id: int | None = None
    category_id: int | None = None
    total_copies: int | None =Field(default=None,ge=0)
    published_year: int | None = None


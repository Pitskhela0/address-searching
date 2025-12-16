from pydantic import BaseModel


class SearchPersonInfo(BaseModel):
    person_id: int | None = None
    first_name: str | None = None
    surname: str | None = None


class PersonBase(BaseModel):
    person_id: int
    surname: str
    name: str
    dob: str
    fact_address: str
    fact_being: str


class DatabaseResult(PersonBase):
    image_path: str | None
    addresses: list[str]


class CeskoResult(PersonBase):
    image_bytes: bytes | None
    address: str


class PersonResult(BaseModel):
    person_id: int
    surname: str
    name: str
    dob: str
    address: list[str]
    fact_address: str
    fact_being: str

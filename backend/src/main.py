from fastapi import FastAPI, APIRouter, Response

from backend.src.common.dto import SearchPersonInfo
from backend.src.services.search.general.search_manager import SearchManager
from backend.src.services.search.image.image_search import ImageSearch

app = FastAPI()
search_router = APIRouter()


@search_router.get("/person")
async def get(
        person_id: int | None = None,
        first_name: str | None = None,
        surname: str | None = None,
        page: int = 1,
        page_size: int = 10
) -> dict:

    result: dict = await SearchManager().search(
        SearchPersonInfo(
            person_id=person_id,
            first_name=first_name,
            surname=surname
        )
    )

    items: list = result.get("addresses", [])

    start: int = (page - 1) * page_size
    end: int = start + page_size

    return {
        "items": items[start:end]
    }


@search_router.get("/persons/{person_id}/image")
async def get_image(person_id: int) -> Response:
    image_bytes = await ImageSearch.search(person_id)
    return Response(content=image_bytes, media_type="image/png")


app.include_router(search_router)

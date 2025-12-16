from backend.src.common.dto import SearchPersonInfo
from backend.src.services.search.general.id_search import SearchByPersonID
from backend.src.services.search.general.id_surname_search import SearchByPersonIDAndSurname
from backend.src.services.search.general.name_surname_search import SearchByNameAndSurname


class SearchManager:
    def __init__(self):
        self.strategies = [
            SearchByPersonID(),
            SearchByPersonIDAndSurname(),
            SearchByNameAndSurname()
        ]

    async def search(self, person_data: SearchPersonInfo) -> dict:
        for strategy in self.strategies:
            if strategy.can_handle(person_data):
                return await strategy.search_person(person_data)

        return {"message": "incomplete general parameters"}

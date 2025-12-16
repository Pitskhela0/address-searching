from abc import ABC, abstractmethod

from backend.src.common.dto import SearchPersonInfo


class SearchStrategy(ABC):
    @abstractmethod
    def can_handle(self, person_data: SearchPersonInfo) -> bool:
        pass

    @abstractmethod
    async def search_person(self, person_data: SearchPersonInfo):
        pass

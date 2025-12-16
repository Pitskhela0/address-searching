from backend.src.common.dto import SearchPersonInfo, DatabaseResult, CeskoResult
from backend.src.services.search.general.strategy import SearchStrategy


class SearchByPersonIDAndSurname(SearchStrategy):
    def can_handle(self, person_data: SearchPersonInfo) -> bool:
        return (
                person_data.person_id is not None
                and person_data.surname is not None
        )

    async def search_person(self, person_data: SearchPersonInfo) -> dict:
        person_id: int = person_data.person_id
        surname: str = person_data.surname

        db_result: DatabaseResult | None = await Database.search_by_id(person_id)

        if db_result:
            DoubleChecking.verify_person_with_surname.delay(
                person_id,
                surname,
            )

            return {
                "addresses": db_result.addresses
            }

        cesko_result: CeskoResult | None = await CeskoGe.search(person_id, surname)

        if cesko_result:
            Database.save_address(person_id, cesko_result)

            return {
                "addresses": [cesko_result.address]
            }

        return {"addresses": []}

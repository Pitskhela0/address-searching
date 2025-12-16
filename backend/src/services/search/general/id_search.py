from backend.src.common.dto import SearchPersonInfo, DatabaseResult, CeskoResult
from backend.src.services.search.general.strategy import SearchStrategy
from backend.src.tasks.verification import verify_person_by_id_task


class SearchByPersonID(SearchStrategy):
    def can_handle(self, person_data: SearchPersonInfo) -> bool:
        return (
                person_data.person_id is not None
                and not person_data.first_name
                and not person_data.surname
        )

    async def search_person(self, person_data: SearchPersonInfo) -> dict:
        person_id: int = person_data.person_id

        db_result: DatabaseResult | None = await Database.search_by_id(person_id)

        if db_result:
            verify_person_by_id_task.delay(person_id)

            return {
                "addresses": db_result.address
            }

        surname: str | None = await MyGovGe.search_surname(person_id)

        if not surname:
            return {"addresses": []}

        cesko_result: CeskoResult | None = await CeskoGe.search(person_id, surname)

        if cesko_result:
            Database.save_address(person_id, cesko_result)  # celery task

            return {
                "addresses": [cesko_result.address]
            }

        return {"addresses": []}

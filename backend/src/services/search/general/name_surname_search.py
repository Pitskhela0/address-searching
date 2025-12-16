from backend.src.common.dto import (
    SearchPersonInfo,
    DatabaseResult,
    CeskoResult,
    PersonResult,
)
from backend.src.services.search.general.strategy import SearchStrategy
from backend.src.tasks.verification import verify_person_by_id_task


class SearchByNameAndSurname(SearchStrategy):
    DEFAULT_LIMIT: int = 10
    DB_SAFE_LIMIT: int = 100

    def can_handle(self, person_data: SearchPersonInfo) -> bool:
        return (
            person_data.first_name is not None
            and person_data.surname is not None
        )

    async def search_person(self, person_data: SearchPersonInfo) -> dict:
        first_name: str = person_data.first_name
        surname: str = person_data.surname

        db_results: list[DatabaseResult] = await Database.search_many_by_name_surname(
            first_name=first_name,
            surname=surname,
            limit=self.DB_SAFE_LIMIT
        )

        if db_results:
            for p in db_results:
                verify_person_by_id_task.delay(p.person_id)

            return {
                "results": [
                    PersonResult(
                        person_id=p.person_id,
                        surname=p.surname,
                        name=p.name,
                        dob=p.dob,
                        address=p.addresses,
                        fact_address=p.fact_address,
                        fact_being=p.fact_being,
                    )
                    for p in db_results
                ]
            }

        ids: list[int] = await MyGovGe.search_ids(
            first_name=first_name,
            surname=surname,
            limit=self.DEFAULT_LIMIT,
        )

        if not ids:
            return {"results": []}

        ids = list(dict.fromkeys(ids))

        cesko_results: list[CeskoResult] = await CeskoGe.search_many(
            ids=ids,
            surname=surname,
        )

        DatabaseTasks.save_many.delay(cesko_results)  # celery task

        BackgroundFullNameSearch.run.delay(
            first_name=first_name,
            surname=surname,
            skip_ids=ids,
        )  # celery task

        return {
            "results": [
                PersonResult(
                    person_id=c.person_id,
                    surname=c.surname,
                    name=c.name,
                    dob=c.dob,
                    address=[c.address],
                    fact_address=c.fact_address,
                    fact_being=c.fact_being,
                )
                for c in cesko_results
            ]
        }

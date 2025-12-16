from backend.src.common.dto import DatabaseResult, CeskoResult, PersonResult


class AddressMerger:
    @staticmethod
    def merge_response_data(
        cesko_results: list[CeskoResult],
        db_results: list[DatabaseResult],
    ) -> list[list[PersonResult]]:

        grouped: dict[int, list[PersonResult]] = {}

        def add_result(result: PersonResult) -> None:
            group = grouped.setdefault(result.person_id, [])

            for existing in group:
                if (
                    existing.address == result.address
                    and existing.fact_address == result.fact_address
                    and existing.fact_being == result.fact_being
                ):
                    return

            group.append(result)

        # DB results (historical)
        for db in db_results:
            add_result(
                PersonResult(
                    person_id=db.person_id,
                    surname=db.surname,
                    name=db.name,
                    dob=db.dob,
                    address=db.address,
                    fact_address=db.fact_address,
                    fact_being=db.fact_being,
                )
            )

        # Cesko results (current)
        for cesko in cesko_results:
            add_result(
                PersonResult(
                    person_id=cesko.person_id,
                    surname=cesko.surname,
                    name=cesko.name,
                    dob=cesko.dob,
                    address=cesko.address,
                    fact_address=cesko.fact_address,
                    fact_being=cesko.fact_being,
                )
            )

        return list(grouped.values())

class PersonVerifier:
    """
    Domain service responsible for verifying and reconciling person data
    against external sources.
    """
    @staticmethod
    def verify_by_id(person_id: int) -> None:
        ...

    @staticmethod
    def verify_by_id_and_surname(person_id: int, surname: str) -> None:
        ...

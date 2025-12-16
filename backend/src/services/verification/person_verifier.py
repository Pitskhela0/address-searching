class PersonVerifier:
    """
    celery task, goes to external resources to check validity of database result
    """
    @staticmethod
    def verify_by_id(person_id: int) -> None:
        ...

    """
    celery task, goes to external resources to check validity of database result
    """
    @staticmethod
    def verify_by_id_and_surname(person_id: int, surname: str) -> None:
        ...

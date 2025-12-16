from backend.src.celery_app import celery_app
from backend.src.services.verification.person_verifier import PersonVerifier


@celery_app.task(bind=True, autoretry_for=(Exception,), retry_backoff=60)
def verify_person_by_id_task(self, person_id: int):
    PersonVerifier.verify_by_id(person_id)


@celery_app.task(bind=True, autoretry_for=(Exception,), retry_backoff=60)
def verify_person_by_id_and_surname_task(self, person_id: int, surname: str):
    PersonVerifier.verify_by_id_and_surname(person_id, surname)

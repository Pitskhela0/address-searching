from datetime import datetime
from typing import Optional


class Database:
    @staticmethod
    def get_last_verified_at(person_id: int) -> Optional[datetime]:
        ...

    @staticmethod
    def update_last_verified_at(person_id: int, ts: datetime) -> None:
        ...

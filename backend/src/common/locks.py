import redis


redis_client = redis.Redis(
    host='redis',
    port=6379,
    db=0,
    decode_responses=True
)


class PersonVerificationLock:
    def __init__(self, person_id: int, ttl: int = 300):
        self.person_id = person_id
        self.ttl = ttl
        self.key = f"lock:verify:person:{person_id}"
        self.acquired = False

    def __enter__(self) -> bool:
        result = redis_client.set(
            self.key,
            "1",
            nx=True,
            ex=self.ttl
        )

        self.acquired = result
        return self.acquired

    def __exit__(self, exc_type, exc_val, exc_tb) -> None:
        if self.acquired:
            redis_client.delete(self.key)

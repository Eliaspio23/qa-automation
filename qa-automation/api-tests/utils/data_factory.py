import random
import time


def _unique_id() -> int:
    """Gera ID único baseado em timestamp para evitar conflitos em paralelo."""
    return int(time.time() * 1000) % 2_000_000 + random.randint(1, 999)


class PetFactory:
    @staticmethod
    def create(status: str = "available") -> dict:
        uid = _unique_id()
        return {
            "id": uid,
            "category": {"id": 1, "name": "Dogs"},
            "name": f"Pet_{uid}",
            "photoUrls": ["https://example.com/pet.jpg"],
            "tags": [{"id": 1, "name": "tag_test"}],
            "status": status,
        }


class OrderFactory:
    @staticmethod
    def create() -> dict:
        uid = _unique_id() % 10 + 1  # IDs 1-10 aceitos pela API
        return {
            "id": uid,
            "petId": _unique_id(),
            "quantity": random.randint(1, 5),
            "shipDate": "2025-01-01T00:00:00.000Z",
            "status": "placed",
            "complete": False,
        }


class UserFactory:
    @staticmethod
    def create() -> dict:
        uid = _unique_id()
        return {
            "id": uid,
            "username": f"user_{uid}",
            "firstName": "Test",
            "lastName": "User",
            "email": f"user_{uid}@test.com",
            "password": "Test@1234",
            "phone": "11999999999",
            "userStatus": 1,
        }

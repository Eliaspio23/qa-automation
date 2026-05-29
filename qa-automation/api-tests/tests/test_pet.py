import pytest
import allure
from utils.api_client import APIClient
from utils.data_factory import PetFactory

BASE_URL = "https://petstore.swagger.io/v2"


@allure.suite("Pet Endpoints")
class TestPet:

    @pytest.fixture(autouse=True)
    def setup(self):
        self.client = APIClient(BASE_URL)
        self.pet = PetFactory.create()

    # ── CREATE ──────────────────────────────────────────────────────────────

    @allure.title("POST /pet - Criar pet com sucesso")
    def test_create_pet(self):
        response = self.client.post("/pet", json=self.pet)
        assert response.status_code == 200
        body = response.json()
        assert body["id"] == self.pet["id"]
        assert body["name"] == self.pet["name"]
        assert body["status"] == self.pet["status"]

    @allure.title("POST /pet - Rejeitar payload inválido")
    def test_create_pet_invalid_payload(self):
        response = self.client.post("/pet", json={"invalid": True})
        assert response.status_code in (400, 405, 500)

    # ── READ ────────────────────────────────────────────────────────────────

    @allure.title("GET /pet/{id} - Buscar pet por ID")
    def test_get_pet_by_id(self):
        self.client.post("/pet", json=self.pet)
        response = self.client.get(f"/pet/{self.pet['id']}")
        assert response.status_code == 200
        assert response.json()["id"] == self.pet["id"]

    @allure.title("GET /pet/{id} - Pet inexistente retorna 404")
    def test_get_pet_not_found(self):
        response = self.client.get("/pet/999999999999")
        assert response.status_code == 404

    @allure.title("GET /pet/findByStatus - Filtrar pets por status")
    @pytest.mark.parametrize("status", ["available", "pending", "sold"])
    def test_find_pets_by_status(self, status):
        response = self.client.get("/pet/findByStatus", params={"status": status})
        assert response.status_code == 200
        pets = response.json()
        assert isinstance(pets, list)
        for pet in pets:
            assert pet["status"] == status

    # ── UPDATE ──────────────────────────────────────────────────────────────

    @allure.title("PUT /pet - Atualizar pet existente")
    def test_update_pet(self):
        self.client.post("/pet", json=self.pet)
        updated = {**self.pet, "name": "UpdatedName", "status": "sold"}
        response = self.client.put("/pet", json=updated)
        assert response.status_code == 200
        assert response.json()["name"] == "UpdatedName"
        assert response.json()["status"] == "sold"

    @allure.title("POST /pet/{id} - Atualizar pet via form data")
    def test_update_pet_with_form(self):
        self.client.post("/pet", json=self.pet)
        response = self.client.post(
            f"/pet/{self.pet['id']}",
            data={"name": "FormUpdated", "status": "pending"},
        )
        assert response.status_code == 200

    # ── DELETE ──────────────────────────────────────────────────────────────

    @allure.title("DELETE /pet/{id} - Deletar pet existente")
    def test_delete_pet(self):
        self.client.post("/pet", json=self.pet)
        response = self.client.delete(f"/pet/{self.pet['id']}")
        assert response.status_code == 200
        check = self.client.get(f"/pet/{self.pet['id']}")
        assert check.status_code == 404

    @allure.title("DELETE /pet/{id} - Deletar pet inexistente retorna 404")
    def test_delete_pet_not_found(self):
        response = self.client.delete("/pet/999999999999")
        assert response.status_code == 404

    # ── UPLOAD ──────────────────────────────────────────────────────────────

    @allure.title("POST /pet/{id}/uploadFile - Upload de imagem")
    def test_upload_pet_image(self, tmp_path):
        self.client.post("/pet", json=self.pet)
        img = tmp_path / "pet.jpg"
        img.write_bytes(b"\xff\xd8\xff\xe0" + b"\x00" * 100)
        with open(img, "rb") as f:
            response = self.client.post(
                f"/pet/{self.pet['id']}/uploadFile",
                files={"file": ("pet.jpg", f, "image/jpeg")},
            )
        assert response.status_code == 200

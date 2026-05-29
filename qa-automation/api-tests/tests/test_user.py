import pytest
import allure
from utils.api_client import APIClient
from utils.data_factory import UserFactory

BASE_URL = "https://petstore.swagger.io/v2"


@allure.suite("User Endpoints")
class TestUser:

    @pytest.fixture(autouse=True)
    def setup(self):
        self.client = APIClient(BASE_URL)
        self.user = UserFactory.create()

    # ── CREATE ──────────────────────────────────────────────────────────────

    @allure.title("POST /user - Criar usuário com sucesso")
    def test_create_user(self):
        response = self.client.post("/user", json=self.user)
        assert response.status_code == 200

    @allure.title("POST /user/createWithArray - Criar múltiplos usuários (array)")
    def test_create_users_with_array(self):
        users = [UserFactory.create(), UserFactory.create()]
        response = self.client.post("/user/createWithArray", json=users)
        assert response.status_code == 200

    @allure.title("POST /user/createWithList - Criar múltiplos usuários (list)")
    def test_create_users_with_list(self):
        users = [UserFactory.create(), UserFactory.create()]
        response = self.client.post("/user/createWithList", json=users)
        assert response.status_code == 200

    # ── READ ────────────────────────────────────────────────────────────────

    @allure.title("GET /user/{username} - Buscar usuário por username")
    def test_get_user_by_username(self):
        self.client.post("/user", json=self.user)
        response = self.client.get(f"/user/{self.user['username']}")
        assert response.status_code == 200
        assert response.json()["username"] == self.user["username"]

    @allure.title("GET /user/{username} - Usuário inexistente retorna 404")
    def test_get_user_not_found(self):
        response = self.client.get("/user/usuario_que_nao_existe_xyz")
        assert response.status_code == 404

    # ── AUTH ────────────────────────────────────────────────────────────────

    @allure.title("GET /user/login - Login com credenciais válidas")
    def test_login(self):
        self.client.post("/user", json=self.user)
        response = self.client.get(
            "/user/login",
            params={"username": self.user["username"], "password": self.user["password"]},
        )
        assert response.status_code == 200
        assert "logged in" in response.json().get("message", "").lower()

    @allure.title("GET /user/login - Login com credenciais inválidas")
    def test_login_invalid_credentials(self):
        response = self.client.get(
            "/user/login",
            params={"username": "", "password": ""},
        )
        assert response.status_code in (400, 401)

    @allure.title("GET /user/logout - Logout do usuário")
    def test_logout(self):
        response = self.client.get("/user/logout")
        assert response.status_code == 200

    # ── UPDATE ──────────────────────────────────────────────────────────────

    @allure.title("PUT /user/{username} - Atualizar dados do usuário")
    def test_update_user(self):
        self.client.post("/user", json=self.user)
        updated = {**self.user, "email": "updated@email.com", "firstName": "Updated"}
        response = self.client.put(f"/user/{self.user['username']}", json=updated)
        assert response.status_code == 200

    # ── DELETE ──────────────────────────────────────────────────────────────

    @allure.title("DELETE /user/{username} - Deletar usuário existente")
    def test_delete_user(self):
        self.client.post("/user", json=self.user)
        response = self.client.delete(f"/user/{self.user['username']}")
        assert response.status_code == 200
        check = self.client.get(f"/user/{self.user['username']}")
        assert check.status_code == 404

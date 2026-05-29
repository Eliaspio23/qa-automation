import pytest
import allure
from utils.api_client import APIClient
from utils.data_factory import OrderFactory

BASE_URL = "https://petstore.swagger.io/v2"


@allure.suite("Store Endpoints")
class TestStore:

    @pytest.fixture(autouse=True)
    def setup(self):
        self.client = APIClient(BASE_URL)
        self.order = OrderFactory.create()

    # ── INVENTORY ───────────────────────────────────────────────────────────

    @allure.title("GET /store/inventory - Retornar inventário da loja")
    def test_get_inventory(self):
        response = self.client.get("/store/inventory")
        assert response.status_code == 200
        body = response.json()
        assert isinstance(body, dict)
        assert len(body) > 0

    # ── ORDER ────────────────────────────────────────────────────────────────

    @allure.title("POST /store/order - Criar pedido com sucesso")
    def test_create_order(self):
        response = self.client.post("/store/order", json=self.order)
        assert response.status_code == 200
        body = response.json()
        assert body["id"] == self.order["id"]
        assert body["petId"] == self.order["petId"]
        assert body["status"] == self.order["status"]

    @allure.title("GET /store/order/{id} - Buscar pedido por ID")
    def test_get_order_by_id(self):
        self.client.post("/store/order", json=self.order)
        response = self.client.get(f"/store/order/{self.order['id']}")
        assert response.status_code == 200
        assert response.json()["id"] == self.order["id"]

    @allure.title("GET /store/order/{id} - Pedido inexistente retorna 404")
    def test_get_order_not_found(self):
        response = self.client.get("/store/order/999999")
        assert response.status_code == 404

    @allure.title("DELETE /store/order/{id} - Deletar pedido existente")
    def test_delete_order(self):
        self.client.post("/store/order", json=self.order)
        response = self.client.delete(f"/store/order/{self.order['id']}")
        assert response.status_code == 200
        check = self.client.get(f"/store/order/{self.order['id']}")
        assert check.status_code == 404

    @allure.title("POST /store/order - Rejeitar pedido com ID inválido")
    def test_create_order_invalid_id(self):
        bad_order = {**self.order, "id": -1}
        response = self.client.post("/store/order", json=bad_order)
        assert response.status_code in (400, 404, 500)

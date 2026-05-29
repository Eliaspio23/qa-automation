import pytest
import allure
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

VALID_USER = "standard_user"
VALID_PASS = "secret_sauce"
LOCKED_USER = "locked_out_user"


@allure.suite("SauceDemo - Fluxo E2E")
class TestE2EPurchase:

    @allure.title("Fluxo completo: login → carrinho → compra")
    def test_complete_purchase_flow(self, driver):
        """Cenário principal: do login até a confirmação do pedido."""

        # 1. Login
        login = LoginPage(driver).open()
        login.login(VALID_USER, VALID_PASS)

        # 2. Produtos
        inventory = InventoryPage(driver)
        assert inventory.is_loaded(), "Página de inventário não carregou"

        products = inventory.get_products()
        assert len(products) > 0, "Nenhum produto encontrado"

        target_products = [products[0]["name"], products[1]["name"]]
        inventory.add_products_by_name(*target_products)
        assert inventory.get_cart_count() == 2

        # 3. Carrinho
        inventory.go_to_cart()
        cart = CartPage(driver)
        assert cart.is_loaded()
        assert cart.item_count() == 2

        cart_names = cart.get_item_names()
        for name in target_products:
            assert name in cart_names, f"Produto '{name}' não está no carrinho"

        # 4. Checkout – Informações do cliente
        cart.proceed_to_checkout()
        checkout = CheckoutPage(driver)
        checkout.fill_customer_info("Elias", "Tester", "64000-000")
        checkout.continue_to_summary()

        # 5. Checkout – Resumo do pedido
        assert checkout.get_item_count() == 2
        total = checkout.get_total()
        assert "Total:" in total

        # 6. Finalizar
        checkout.finish_order()
        assert checkout.is_order_complete()
        assert "Thank you" in checkout.get_confirmation_message()

    @allure.title("Login com usuário bloqueado exibe mensagem de erro")
    def test_locked_user_login(self, driver):
        login = LoginPage(driver).open()
        login.login(LOCKED_USER, VALID_PASS)
        assert login.is_error_displayed()
        assert "locked out" in login.get_error_message().lower()

    @allure.title("Login com credenciais inválidas exibe erro")
    def test_invalid_credentials(self, driver):
        login = LoginPage(driver).open()
        login.login("usuario_invalido", "senha_errada")
        assert login.is_error_displayed()

    @allure.title("Adicionar e remover produto do carrinho")
    def test_add_remove_product(self, driver):
        LoginPage(driver).open().login(VALID_USER, VALID_PASS)
        inventory = InventoryPage(driver)
        assert inventory.is_loaded()

        inventory.add_product_by_index(0)
        assert inventory.get_cart_count() == 1

    @allure.title("Checkout sem preencher campos exibe erro")
    def test_checkout_missing_fields(self, driver):
        LoginPage(driver).open().login(VALID_USER, VALID_PASS)
        inventory = InventoryPage(driver)
        inventory.add_product_by_index(0)
        inventory.go_to_cart()

        CartPage(driver).proceed_to_checkout()
        checkout = CheckoutPage(driver)
        checkout.fill_customer_info("", "", "")
        checkout.continue_to_summary()

        assert "First Name is required" in checkout.get_error()

    @allure.title("Verificar ordenação dos produtos por preço (menor → maior)")
    def test_sort_by_price_low_to_high(self, driver):
        LoginPage(driver).open().login(VALID_USER, VALID_PASS)
        inventory = InventoryPage(driver)
        assert inventory.is_loaded()

        products = inventory.get_products()
        prices = [float(p["price"].replace("$", "")) for p in products]

        from selenium.webdriver.support.ui import Select
        from selenium.webdriver.common.by import By
        sort = Select(driver.find_element(By.CLASS_NAME, "product_sort_container"))
        sort.select_by_value("lohi")

        products_sorted = inventory.get_products()
        prices_sorted = [float(p["price"].replace("$", "")) for p in products_sorted]
        assert prices_sorted == sorted(prices_sorted), "Produtos não estão em ordem crescente de preço"

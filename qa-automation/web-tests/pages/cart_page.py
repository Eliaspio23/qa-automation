from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CartPage(BasePage):
    """Page Object da tela de carrinho."""

    _ITEMS = (By.CLASS_NAME, "cart_item")
    _ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")
    _CHECKOUT_BTN = (By.ID, "checkout")
    _CONTINUE_BTN = (By.ID, "continue-shopping")
    _REMOVE_BTN = (By.CSS_SELECTOR, ".cart_button")

    def is_loaded(self) -> bool:
        return "cart" in self.current_url

    def get_item_names(self) -> list[str]:
        return [e.text for e in self.find_all(self._ITEM_NAME)]

    def item_count(self) -> int:
        return len(self.find_all(self._ITEMS))

    def proceed_to_checkout(self):
        self.click(self._CHECKOUT_BTN)
        return self

    def continue_shopping(self):
        self.click(self._CONTINUE_BTN)
        return self

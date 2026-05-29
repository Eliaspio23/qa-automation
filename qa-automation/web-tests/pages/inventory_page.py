from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class InventoryPage(BasePage):
    """Page Object da listagem de produtos."""

    _TITLE = (By.CLASS_NAME, "title")
    _ITEMS = (By.CLASS_NAME, "inventory_item")
    _ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")
    _ITEM_PRICE = (By.CLASS_NAME, "inventory_item_price")
    _ADD_BTN = (By.CSS_SELECTOR, ".btn_inventory")
    _CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    _CART_ICON = (By.CLASS_NAME, "shopping_cart_link")
    _SORT_SELECT = (By.CLASS_NAME, "product_sort_container")

    def is_loaded(self) -> bool:
        return self.is_visible(self._TITLE)

    def get_products(self) -> list:
        """Retorna lista de dicts com nome e preço de cada produto visível."""
        names = [e.text for e in self.find_all(self._ITEM_NAME)]
        prices = [e.text for e in self.find_all(self._ITEM_PRICE)]
        return [{"name": n, "price": p} for n, p in zip(names, prices)]

    def add_product_by_index(self, index: int = 0):
        """Adiciona produto pelo índice (0 = primeiro da lista)."""
        buttons = self.find_all(self._ADD_BTN)
        buttons[index].click()
        return self

    def add_products_by_name(self, *names: str):
        """Adiciona produtos por nome exato."""
        for item in self.find_all(self._ITEMS):
            item_name = item.find_element(By.CLASS_NAME, "inventory_item_name").text
            if item_name in names:
                item.find_element(By.CLASS_NAME, "btn_inventory").click()
        return self

    def get_cart_count(self) -> int:
        try:
            return int(self.get_text(self._CART_BADGE))
        except Exception:
            return 0

    def go_to_cart(self):
        self.click(self._CART_ICON)
        return self

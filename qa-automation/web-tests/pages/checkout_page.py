from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CheckoutPage(BasePage):
    """Page Object das etapas de checkout."""

    # Step One – formulário
    _FIRST_NAME = (By.ID, "first-name")
    _LAST_NAME = (By.ID, "last-name")
    _POSTAL_CODE = (By.ID, "postal-code")
    _CONTINUE_BTN = (By.ID, "continue")
    _ERROR_MSG = (By.CSS_SELECTOR, "[data-test='error']")

    # Step Two – resumo do pedido
    _SUMMARY_ITEMS = (By.CLASS_NAME, "cart_item")
    _ITEM_TOTAL = (By.CLASS_NAME, "summary_subtotal_label")
    _TAX = (By.CLASS_NAME, "summary_tax_label")
    _TOTAL = (By.CLASS_NAME, "summary_total_label")
    _FINISH_BTN = (By.ID, "finish")

    # Confirmação
    _COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")
    _BACK_HOME_BTN = (By.ID, "back-to-products")

    def fill_customer_info(self, first: str, last: str, postal: str):
        self.type(self._FIRST_NAME, first)
        self.type(self._LAST_NAME, last)
        self.type(self._POSTAL_CODE, postal)
        return self

    def continue_to_summary(self):
        self.click(self._CONTINUE_BTN)
        return self

    def get_error(self) -> str:
        return self.get_text(self._ERROR_MSG)

    def get_total(self) -> str:
        return self.get_text(self._TOTAL)

    def get_item_count(self) -> int:
        return len(self.find_all(self._SUMMARY_ITEMS))

    def finish_order(self):
        self.click(self._FINISH_BTN)
        return self

    def is_order_complete(self) -> bool:
        return self.is_visible(self._COMPLETE_HEADER)

    def get_confirmation_message(self) -> str:
        return self.get_text(self._COMPLETE_HEADER)

    def back_to_home(self):
        self.click(self._BACK_HOME_BTN)
        return self

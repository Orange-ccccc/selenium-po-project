"""Page Object for Bing search page."""

from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

from pages.base_page import BasePage


class BingPage(BasePage):
    """Encapsulate Bing page elements and actions."""

    URL = "https://www.bing.com"

    # Element locators
    SEARCH_BOX = (By.ID, "sb_form_q")
    SEARCH_BUTTON = (By.ID, "sb_form_go")

    def open(self) -> "BingPage":
        """Open Bing homepage."""
        super().open(self.URL)
        return self

    def input_keyword(self, keyword: str) -> "BingPage":
        """Enter a keyword into the search box."""
        self.send_keys(self.SEARCH_BOX, keyword)
        return self

    def press_enter(self) -> "BingPage":
        """Press Enter in the search box to submit the form."""
        search_box = self.find_visible_element(self.SEARCH_BOX)
        search_box.send_keys(Keys.ENTER)
        return self

    def search(self, keyword: str) -> "BingPage":
        """Full search flow: open Bing, input keyword, press Enter."""
        self.open().input_keyword(keyword).press_enter()
        self.wait_for_title(keyword)
        return self

    def get_search_box_value(self) -> str:
        """Return the current value of the search box (useful for checks)."""
        element = self.find_visible_element(self.SEARCH_BOX)
        return element.get_attribute("value") or ""

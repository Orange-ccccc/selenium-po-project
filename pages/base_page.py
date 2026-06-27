"""Base page class for all Page Objects."""

from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    """Provide common actions that any page can reuse."""

    # Default timeout for explicit waits
    DEFAULT_TIMEOUT = 10

    def __init__(self, driver: WebDriver):
        """Each page needs a WebDriver instance."""
        self.driver = driver

    def open(self, url: str) -> "BasePage":
        """Open a URL and return self for chaining."""
        self.driver.get(url)
        return self

    def find_element(self, locator: tuple[By, str], timeout: int | None = None) -> WebElement:
        """Wait until an element is present in DOM and return it."""
        wait_time = timeout or self.DEFAULT_TIMEOUT
        return WebDriverWait(self.driver, wait_time).until(
            EC.presence_of_element_located(locator)
        )

    def find_visible_element(self, locator: tuple[By, str], timeout: int | None = None) -> WebElement:
        """Wait until an element is visible on the page and return it."""
        wait_time = timeout or self.DEFAULT_TIMEOUT
        return WebDriverWait(self.driver, wait_time).until(
            EC.visibility_of_element_located(locator)
        )

    def click(self, locator: tuple[By, str], timeout: int | None = None) -> None:
        """Wait for an element to be clickable, then click it."""
        wait_time = timeout or self.DEFAULT_TIMEOUT
        element = WebDriverWait(self.driver, wait_time).until(
            EC.element_to_be_clickable(locator)
        )
        element.click()

    def send_keys(self, locator: tuple[By, str], text: str, timeout: int | None = None) -> None:
        """Wait for an input element to be visible, then type text."""
        element = self.find_visible_element(locator, timeout)
        element.clear()
        element.send_keys(text)

    def get_title(self) -> str:
        """Return the current page title."""
        return self.driver.title

    def wait_for_title(self, substring: str, timeout: int | None = None) -> bool:
        """Wait until the page title contains the given substring."""
        wait_time = timeout or self.DEFAULT_TIMEOUT
        try:
            WebDriverWait(self.driver, wait_time).until(
                EC.title_contains(substring)
            )
            return True
        except Exception:
            return False

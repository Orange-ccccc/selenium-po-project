"""Shared pytest fixtures."""

import pytest
from selenium import webdriver
from selenium.webdriver.edge.service import Service as EdgeService
from webdriver_manager.microsoft import EdgeChromiumDriverManager


@pytest.fixture(scope="session")
def driver():
    """Provide a shared Edge WebDriver for the whole test session."""
    drv = webdriver.Edge(
        service=EdgeService(EdgeChromiumDriverManager().install())
    )
    drv.implicitly_wait(10)
    drv.maximize_window()

    yield drv

    drv.quit()

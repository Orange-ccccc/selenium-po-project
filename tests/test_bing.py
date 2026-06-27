"""PO mode tests for Bing search."""

import pytest

from pages.bing_page import BingPage


@pytest.mark.parametrize("keyword", [
    "长沙学院",
    "Python",
    "Selenium",
])
def test_search(driver, keyword):
    """Parameterized search test: one test runs for multiple keywords."""
    page = BingPage(driver)
    page.search(keyword)

    assert keyword in page.get_title(), (
        f"Expected title to contain '{keyword}', got '{page.get_title()}'"
    )
    print(f"✅ 搜索 '{keyword}' 通过！标题: {page.get_title()}")


def test_search_box_input_value(driver):
    """Check that the search box really receives the typed keyword."""
    page = BingPage(driver)
    page.open().input_keyword("长沙学院")

    assert page.get_search_box_value() == "长沙学院", (
        "Search box value does not match the input keyword"
    )
    print("✅ 搜索框输入值检查通过！")

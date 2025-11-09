import pytest
import allure
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from constants import WAIT_TIMEOUT
from pages.manager_page import ManagerPage
from utils.test_data import SORT_CUSTOMERS, DELETE_CUSTOMERS
from utils.helpers import generate_post_code


@pytest.fixture(scope="function")
def driver():
    with allure.step("Инициализация браузера Chrome"):
        chrome_options = Options()
        chrome_options.add_argument("--start-maximized")
        chrome_options.add_argument("--disable-blink-features=AutomationControlled")

        driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install()),
            options=chrome_options
        )
        driver.implicitly_wait(WAIT_TIMEOUT)

    yield driver

    with allure.step("Закрытие браузера"):
        driver.quit()

def pytest_addoption(parser):
    parser.addini("base_url", "Base URL for testing", default="https://default-url.example.com")

@pytest.fixture(scope="session")
def base_url(pytestconfig):
    return pytestconfig.getini("base_url")


def pytest_configure(config):
    config.addinivalue_line(
        "markers", "smoke: Smoke тесты для быстрой проверки основного функционала"
    )
    config.addinivalue_line(
        "markers", "regression: Регрессионные тесты для полной проверки"
    )
    config.addinivalue_line(
        "markers", "critical: Критически важные тесты"
    )


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()

    if rep.when == "call" and rep.failed:
        if "driver" in item.fixturenames:
            driver = item.funcargs["driver"]
            try:
                allure.attach(
                    driver.get_screenshot_as_png(),
                    name="Screenshot on failure",
                    attachment_type=allure.attachment_type.PNG
                )
            except Exception as e:
                print(f"Failed to take screenshot: {e}")

@pytest.fixture
def add_sort_customers(driver, base_url):
    manager_page = ManagerPage(driver)
    manager_page.open_page(base_url)
    for first_name, last_name, post_code in SORT_CUSTOMERS:
        manager_page.click_add_customer_button()
        manager_page.fill_customer_form(first_name, last_name, post_code)
        manager_page.submit_customer_form()
        manager_page.get_alert_text()
    yield
    # Teardown: удаление добавленных клиентов после теста
    manager_page.click_customers_button()
    for first_name, _, _ in SORT_CUSTOMERS:
        manager_page.search_customer(first_name)
        manager_page.delete_first_customer()
    manager_page.search_customer("")

@pytest.fixture
def add_delete_customers(driver, base_url):
    manager_page = ManagerPage(driver)
    manager_page.open_page(base_url)
    for first_name, last_name, post_code in DELETE_CUSTOMERS:
        manager_page.click_add_customer_button()
        manager_page.fill_customer_form(first_name, last_name, post_code)
        manager_page.submit_customer_form()
        manager_page.get_alert_text()
    yield
    # Teardown: удаление добавленных клиентов после теста
    manager_page.click_customers_button()
    for first_name, _, _ in DELETE_CUSTOMERS:
        manager_page.search_customer(first_name)
        manager_page.delete_first_customer()
    manager_page.search_customer("")

@pytest.fixture
def dynamic_customers(driver, base_url):
    manager_page = ManagerPage(driver)
    manager_page.open_page(base_url)
    lengths = [3, 5, 8]
    created_first_names = []

    for length in lengths:
        post_code = generate_post_code()
        first_name = 'a' * length
        last_name = "Test"
        created_first_names.append(first_name)
        manager_page.click_add_customer_button()
        manager_page.fill_customer_form(first_name, last_name, post_code)
        manager_page.submit_customer_form()
        manager_page.get_alert_text()
    yield created_first_names
    # Teardown: удаляем созданных клиентов
    manager_page.click_customers_button()
    for first_name in created_first_names:
        manager_page.search_customer(first_name)
        manager_page.delete_first_customer()
    manager_page.search_customer("")

import pytest
import allure
from pages.manager_page import ManagerPage
from utils.allure_utils import attach_text
from utils.test_data import SORT_CUSTOMERS


@allure.epic("Bank Manager")
@allure.feature("Customer Management")
@allure.story("Sort Customers")
@allure.title("Тест сортировки клиентов по имени")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.regression
def test_sort_customers_by_first_name(driver, base_url, add_sort_customers):

    manager_page = ManagerPage(driver)

    with allure.step("Открытие таблицы клиентов и сортировка"):
        manager_page.click_customers_button()
        manager_page.click_first_name_header()
        manager_page.click_first_name_header()

    with allure.step("Получение списка имен клиентов"):
        customer_names = manager_page.get_customer_names()
        attach_text("Customer Names List", str(customer_names))

    with allure.step("Проверка, что список отсортирован по алфавиту"):
        our_customers = [name for name in customer_names if name in [c[0] for c in SORT_CUSTOMERS]]

        sorted_customers = sorted(our_customers)
        attach_text("Expected Sorted Order", str(sorted_customers))

        assert our_customers == sorted_customers, "Список клиентов не отсортирован по имени"

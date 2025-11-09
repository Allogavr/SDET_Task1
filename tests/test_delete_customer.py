import pytest
import allure
from pages.manager_page import ManagerPage
from utils.helpers import find_customer_closest_to_average_length
from utils.allure_utils import attach_text


@allure.epic("Bank Manager")
@allure.feature("Customer Management")
@allure.story("Delete Customer")
@allure.title("Тест удаления клиента с именем, близким к среднему")
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.smoke
def test_delete_customer_closest_to_average(driver, base_url, add_delete_customers):

    manager_page = ManagerPage(driver)

    with allure.step("Открытие таблицы клиентов"):
        manager_page.click_customers_button()

    with allure.step("Получение списка имен клиентов"):
        all_customer_names = manager_page.get_customer_names()
        attach_text("All Customer Names", str(all_customer_names))

    with allure.step("Поиск клиента для удаления"):
        customer_to_delete = find_customer_closest_to_average_length(all_customer_names)
        attach_text("Customer to Delete", customer_to_delete)

    with allure.step(f"Удаление клиента: {customer_to_delete}"):
        manager_page.search_customer(customer_to_delete)
        manager_page.delete_first_customer()

    with allure.step("Проверка удаления клиента"):
        manager_page.search_customer("")
        updated_customer_names = manager_page.get_customer_names()
        attach_text("Updated Customer Names", str(updated_customer_names))

        assert customer_to_delete not in updated_customer_names, \
            f"Клиент {customer_to_delete} все еще присутствует в таблице после удаления"


@allure.epic("Bank Manager")
@allure.feature("Customer Management")
@allure.story("Delete Customer")
@allure.title("Тест удаления с динамическими данными")
@allure.description("Тест удаления клиента с использованием динамически генерируемых данных")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.regression
def test_delete_customer_with_generated_data(driver, base_url, dynamic_customers):
    manager_page = ManagerPage(driver)

    with allure.step("Переход к таблице клиентов"):
        manager_page.click_customers_button()

    with allure.step("Получение списка имен"):
        all_names = manager_page.get_customer_names()
        attach_text("All Generated Names", str(all_names))

    with allure.step("Определение клиента для удаления"):
        customer_to_delete = find_customer_closest_to_average_length(all_names)
        attach_text("Customer to Delete", customer_to_delete)

    with allure.step("Удаление клиента"):
        manager_page.search_customer(customer_to_delete)
        manager_page.delete_first_customer()

    with allure.step("Проверка удаления клиента"):
        manager_page.search_customer("")
        updated_names = manager_page.get_customer_names()
        attach_text("Updated Names after Deletion", str(updated_names))

        assert customer_to_delete not in updated_names, \
            f"Клиент {customer_to_delete} не был удален"

import allure

def attach_text(name: str, body: str, attachment_type=allure.attachment_type.TEXT):
    """
    Удобная функция для добавления текстовых вложений в Allure-отчет.
    Можно расширять для других типов или форматирования.
    """
    allure.attach(body, name=name, attachment_type=attachment_type)
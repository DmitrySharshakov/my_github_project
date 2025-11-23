import re
from playwright.sync_api import Page, expect


def test_mortgage(page: Page) -> None:
    #открываем браузер
    page.goto("https://calcus.ru/kalkulyator-investicij")
    #видим название страницы
    expect(page.get_by_role("heading", name="Инвестиционный калькулятор сложного процента с пополнением")).to_be_visible()
    #выбираем вычисление по Доходу
    page.locator("label").filter(has_text="Доход").click()
    # в поле стартовый капитал вводим 2 000 000
    page.locator("input[name=\"sum\"]").click()
    page.locator("input[name=\"sum\"]").fill("2 000 000")
    # в поле срок инвестирования вводим 5 лет
    page.get_by_role("spinbutton").click()
    page.get_by_role("spinbutton").fill("5")
    # в поле ставка вводим 8%
    page.locator("input[name=\"rate\"]").click()
    page.locator("input[name=\"rate\"]").fill("8")
    # выбираем Реинвестировать
    page.locator("label").nth(5).click()
    # видим появилось дополнительные поля
    expect(page.get_by_text("Период реинвестирования")).to_be_visible()
    # вводим доп взнос в 5 000, срок по умолчанию
    page.locator("input[name=\"add_sum\"]").click()
    page.locator("input[name=\"add_sum\"]").fill("5 000")
    page.screenshot(path="Проверка № 1.png")
    # нажимаем кнопку "Рассчитать"
    page.get_by_role("button", name="Рассчитать").click()
    # видим вывод блока расчета, в частности Доход
    expect(page.get_by_text("1 047 075,70 ₽")).to_be_visible()
    page.screenshot(path="Проверка № 2.png")
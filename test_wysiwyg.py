"""
Тест для WYSIWYG Editor (локальная версия с iframe)
Задача: переключиться в iframe, очистить поле, ввести текст,
изменить начертание, проверить, что текст не изменился (содержимое то же).
"""

import os
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


def setup_driver() -> webdriver.Chrome:
    """Настройка и запуск драйвера Chrome"""
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    driver.maximize_window()
    return driver


def switch_to_editor_iframe(driver: webdriver.Chrome) -> None:
    """
    Переключается на iframe, содержащий текстовый редактор
    """
    iframe = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "editor"))
    )
    driver.switch_to.frame(iframe)


def clear_editor(driver: webdriver.Chrome) -> None:
    """
    Очищает текстовое поле в редакторе
    """
    body = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "editor-body"))
    )
    body.clear()
    # Дополнительная очистка через JavaScript
    driver.execute_script("arguments[0].innerHTML = '';", body)
    driver.execute_script("arguments[0].textContent = '';", body)
    time.sleep(0.3)


def enter_text(driver: webdriver.Chrome, text: str) -> None:
    """
    Вводит текст в редактор
    """
    body = driver.find_element(By.ID, "editor-body")
    body.send_keys(text)
    time.sleep(0.3)


def get_editor_text(driver: webdriver.Chrome) -> str:
    """
    Возвращает текст из редактора
    """
    body = driver.find_element(By.ID, "editor-body")
    return body.text


def click_bold_button(driver: webdriver.Chrome) -> None:
    """
    Нажимает кнопку Bold (жирный) вне iframe
    """
    driver.switch_to.default_content()
    bold_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.ID, "bold-btn"))
    )
    bold_button.click()
    switch_to_editor_iframe(driver)


def click_italic_button(driver: webdriver.Chrome) -> None:
    """
    Нажимает кнопку Italic (курсив) вне iframe
    """
    driver.switch_to.default_content()
    italic_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.ID, "italic-btn"))
    )
    italic_button.click()
    switch_to_editor_iframe(driver)


def test_wysiwyg_editor() -> None:
    """
    Основной тест: взаимодействие с iframe, ввод текста, изменение начертания
    """
    driver = setup_driver()
    
    try:
        print("=" * 50)
        print("ТЕСТ: WYSIWYG EDITOR (ЛОКАЛЬНЫЙ)")
        print("=" * 50)
        
        # 1. Открыть локальную страницу с iframe
        print("\n1. Открытие страницы с редактором")
        html_path = os.path.abspath("editor.html")
        driver.get(f"file://{html_path}")
        print("   Страница загружена")
        
        # 2. Переключиться в iframe
        print("\n2. Переключение в iframe редактора")
        switch_to_editor_iframe(driver)
        print("   Переключение выполнено")
        
        # 3. Очистить поле
        print("\n3. Очистка текстового поля")
        clear_editor(driver)
        print("   Поле очищено")
        
        # 4. Ввести новый текст
        print("\n4. Ввод нового текста")
        test_text = "Hello from Selenium!"
        enter_text(driver, test_text)
        print(f"   Введено: '{test_text}'")
        
        # 5. Проверить, что текст введён
        entered_text = get_editor_text(driver)
        print(f"   Текст в редакторе: '{entered_text}'")
        assert entered_text == test_text, \
            f"Ошибка: ожидалось '{test_text}', получено '{entered_text}'"
        print("   Проверка: текст введён корректно")
        
        # 6. Изменить начертание (жирный)
        print("\n5. Изменение начертания (жирный шрифт)")
        click_bold_button(driver)
        print("   Кнопка Bold нажата")
        
        # 7. Изменить начертание (курсив)
        print("\n6. Изменение начертания (курсив)")
        click_italic_button(driver)
        print("   Кнопка Italic нажата")
        
        # 8. Проверить, что текст остался тем же (содержимое не изменилось)
        print("\n7. Проверка, что текст не изменился")
        final_text = get_editor_text(driver)
        print(f"   Текст после изменений: '{final_text}'")
        
        assert final_text == test_text, \
            f"Ошибка: текст изменился! Было '{test_text}', стало '{final_text}'"
        print("   Проверка: текст не изменился (содержимое то же)")
        
        print("\n" + "=" * 50)
        print("ВСЕ ТЕСТЫ ПРОЙДЕНЫ УСПЕШНО")
        print("=" * 50)
        
    except AssertionError as e:
        print(f"\nОШИБКА: {e}")
        raise
    except Exception as e:
        print(f"\nОШИБКА: {e}")
        raise
    finally:
        driver.quit()
        print("\nБраузер закрыт")


if __name__ == "__main__":
    test_wysiwyg_editor()
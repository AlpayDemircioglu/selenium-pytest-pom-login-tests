
import pytest
from selenium import webdriver


@pytest.fixture(scope="class")
def driver(request):
    driver = webdriver.Chrome()   # 🔥 ÖNEMLİ SATIR
    driver.get("https://the-internet.herokuapp.com/login")
    driver.maximize_window()

    request.cls.driver = driver
    yield driver

    driver.quit()

from selenium import webdriver
import pytest


@pytest.fixture(scope="session")
def setupclose():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()
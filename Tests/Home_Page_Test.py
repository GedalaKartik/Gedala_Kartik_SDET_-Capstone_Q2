from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
import time


class Home_Page_Test:

    def __init__(self, driver):
        self.driver = driver

    def launchHomePage(self):
        self.driver.get("https://wordpress.org/")

    def getTitle(self):
        return self.driver.title

    def clickExtend_Themes(self):
        extend_ele = self.driver.find_element(By.XPATH, '//*[@id="modal-1-content"]/ul/li[4]/a/span')

        actions = ActionChains(self.driver)

        actions.move_to_element(extend_ele).perform()

        themes_ele = self.driver.find_element(By.XPATH, '//*[@id="modal-1-content"]/ul/li[4]/ul/li[1]/a/span')

        themes_ele.click()

        time.sleep(3)
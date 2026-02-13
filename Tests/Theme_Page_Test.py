from selenium.webdriver.common.by import By
import time


class Theme_Page_Test:

    def __init__(self, driver):
        self.driver = driver

    def search_Themes(self):
        searchfield = self.driver.find_element(By.XPATH, '//*[@id="wp-block-search__input-8"]')

        searchfield.send_keys("professional")

        element = self.driver.find_element(By.XPATH,'//*[@id="wp--skip-link--target"]/div/div[1]/div[1]/div[1]/form/div/button')
        element.click()

        time.sleep(3)

    def verifyTheme(self):
        image = self.driver.find_element(By.XPATH,'//*[@id="wp--skip-link--target"]/div/div[1]/ul/li[2]/a/div/figure/img')
        return image.is_displayed()
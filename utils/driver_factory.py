from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from utils.config_reader import BROWSER, IMPLICIT_WAIT


class DriverFactory:

    @staticmethod
    def create_driver():

        browser = BROWSER.lower()
        if browser == "chrome":
            driver = webdriver.Chrome(
                service=Service(ChromeDriverManager().install())
            )

        else:
            raise ValueError(f"Browser '{BROWSER}' is not supported.")

        driver.maximize_window()
        driver.implicitly_wait(IMPLICIT_WAIT)

        return driver
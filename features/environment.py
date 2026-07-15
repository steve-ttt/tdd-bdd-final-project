"""
Environment for Behave Testing
"""
import os

from selenium import webdriver
from selenium.common.exceptions import WebDriverException
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager

WAIT_SECONDS = int(os.getenv('WAIT_SECONDS', '30'))
BASE_URL = os.getenv('BASE_URL', 'http://localhost:8080')
DRIVER = os.getenv('DRIVER', 'firefox').lower()


def before_all(context):
    """ Executed once before all tests """
    context.base_url = BASE_URL
    context.wait_seconds = WAIT_SECONDS

    try:
        if 'firefox' in DRIVER:
            context.driver = get_firefox()
        else:
            context.driver = get_chrome()
        context.driver.implicitly_wait(context.wait_seconds)
    except WebDriverException as exc:
        raise RuntimeError(f"Unable to start Selenium driver '{DRIVER}': {exc}") from exc

    context.config.setup_logging()


def after_all(context):
    """ Executed after all tests """
    context.driver.quit()

######################################################################
# Utility functions to create web drivers
######################################################################

def get_chrome():
    """Creates a headless Chrome driver"""
    options = webdriver.ChromeOptions()
    options.add_argument("--no-sandbox")
    options.add_argument("--headless")
    options.add_argument("--disable-dev-shm-usage")
    return webdriver.Chrome(
        service=ChromeService(ChromeDriverManager().install()),
        options=options,
    )


def get_firefox():
    """Creates a headless Firefox driver"""
    options = webdriver.FirefoxOptions()
    options.add_argument("--headless")
    return webdriver.Firefox(
        service=FirefoxService(GeckoDriverManager().install()),
        options=options,
    )
    
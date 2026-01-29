import os
import time
import logging
import pandas as pd
import pytest

from dotenv import load_dotenv
load_dotenv()

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options


# Paths
BASE_DIR = os.path.dirname(os.path.dirname(__file__))
EXCEL_PATH = os.path.join(BASE_DIR, "testdata", "testData.xlsx")
LOG_PATH = os.path.join(BASE_DIR, "logs", "test_execution.log")
SCREENSHOT_DIR = os.path.join(BASE_DIR, "screenshots")

os.makedirs(SCREENSHOT_DIR, exist_ok=True)
os.makedirs(os.path.dirname(LOG_PATH), exist_ok=True)

# Logging Configuration
for handler in logging.root.handlers[:]:
    logging.root.removeHandler(handler)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler(LOG_PATH, mode='a'),
        logging.StreamHandler()
    ],
    force=True
)

logger = logging.getLogger(__name__)
logger.info("Test execution started")
logger.info(f"Log file location: {LOG_PATH}")


def load_test_data():
    try:
        df = pd.read_excel(EXCEL_PATH)
        logger.info(f"Loaded {len(df)} test cases from Excel file")
        return df.values.tolist()
    except FileNotFoundError:
        logger.error(f"Excel file not found: {EXCEL_PATH}")
        pytest.exit(f"Excel file not found: {EXCEL_PATH}")
    except Exception as e:
        logger.error(f"Error loading Excel file: {str(e)}")
        pytest.exit(f"Error loading Excel file: {str(e)}")


BROWSERS = [
    {
        "browser": "Chrome",
        "browser_version": "latest",
        "os": "Windows",
        "os_version": "10"
    },
    {
        "browser": "Firefox",
        "browser_version": "latest",
        "os": "Windows",
        "os_version": "10"
    }
]


@pytest.fixture(params=BROWSERS)
def driver(request):
    username = os.getenv("BROWSERSTACK_USERNAME")
    access_key = os.getenv("BROWSERSTACK_ACCESS_KEY")

    if not username or not access_key:
        logger.error("BrowserStack credentials not found in environment variables")
        pytest.exit("BrowserStack credentials not found in environment variables")

    browser_config = request.param
    logger.info(f"Initializing {browser_config['browser']} on {browser_config['os']} {browser_config['os_version']}")

    options = Options()
    options.set_capability("browserName", browser_config["browser"])
    options.set_capability("browserVersion", browser_config["browser_version"])

    options.set_capability("bstack:options", {
        "os": browser_config["os"],
        "osVersion": browser_config["os_version"],
        "projectName": "SauceDemo DDT",
        "buildName": "Assignment 6",
        "sessionName": f"Login Test - {browser_config['browser']}"
    })

    try:
        driver = webdriver.Remote(
            command_executor=f"https://{username}:{access_key}@hub-cloud.browserstack.com/wd/hub",
            options=options
        )
        logger.info(f"Successfully connected to BrowserStack")
    except Exception as e:
        logger.error(f"Failed to connect to BrowserStack: {str(e)}")
        raise

    yield driver
    
    logger.info(f"Closing browser session")
    driver.quit()


@pytest.mark.parametrize("username,password,expected", load_test_data())
def test_login_ddt_browserstack(driver, username, password, expected):
    wait = WebDriverWait(driver, 15)
    browser = driver.capabilities.get("browserName", "Unknown")
    
    username = str(username) if pd.notna(username) else ""
    password = str(password) if pd.notna(password) else ""
    expected = str(expected).lower() if pd.notna(expected) else ""

    logger.info(f"[{browser}] Testing user: {username} | Expected: {expected}")

    try:
        driver.get("https://www.saucedemo.com/")
        logger.info(f"[{browser}] Navigated to application")

        wait.until(EC.visibility_of_element_located((By.ID, "user-name"))).send_keys(username)
        driver.find_element(By.ID, "password").send_keys(password)
        logger.info(f"[{browser}] Entered credentials")
        
        driver.find_element(By.ID, "login-button").click()
        logger.info(f"[{browser}] Clicked login button")
        
        time.sleep(1)

        if expected == "success":
            wait.until(EC.url_contains("inventory"))
            assert "inventory" in driver.current_url, "URL does not contain 'inventory'"
            logger.info(f"[{browser}] Test passed for user: {username}")

        elif expected == "locked":
            error = wait.until(EC.visibility_of_element_located(
                (By.CSS_SELECTOR, "h3[data-test='error']")
            )).text
            assert "locked out" in error.lower(), f"Expected 'locked out' error, got: {error}"
            logger.info(f"[{browser}] Test passed for user: {username}")

        elif expected == "error":
            error = wait.until(EC.visibility_of_element_located(
                (By.CSS_SELECTOR, "h3[data-test='error']")
            )).text
            assert error != "", "Expected error message, but none found"
            logger.info(f"[{browser}] Test passed for user: {username} | Error: {error}")

        else:
            logger.warning(f"[{browser}] Unknown expected value: {expected}")

    except AssertionError as ae:
        timestamp = time.strftime("%Y%m%d-%H%M%S")
        screenshot_name = f"ASSERTION_{browser}_{username}_{timestamp}.png"
        screenshot_path = os.path.join(SCREENSHOT_DIR, screenshot_name)
        
        driver.save_screenshot(screenshot_path)
        logger.error(f"[{browser}] Test failed for user: {username}")
        logger.error(f"[{browser}] Assertion error: {str(ae)}")
        logger.error(f"[{browser}] Screenshot saved: {screenshot_path}")
        
        raise

    except Exception as e:
        timestamp = time.strftime("%Y%m%d-%H%M%S")
        screenshot_name = f"ERROR_{browser}_{username}_{timestamp}.png"
        screenshot_path = os.path.join(SCREENSHOT_DIR, screenshot_name)
        
        driver.save_screenshot(screenshot_path)
        logger.error(f"[{browser}] Unexpected error for user: {username}")
        logger.error(f"[{browser}] Error: {str(e)}")
        logger.error(f"[{browser}] Screenshot saved: {screenshot_path}")
        
        raise


def pytest_sessionstart(session):
    logger.info("Pytest session started")


def pytest_sessionfinish(session, exitstatus):
    logger.info(f"Pytest session finished with exit status: {exitstatus}")
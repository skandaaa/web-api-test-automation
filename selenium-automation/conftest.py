
import sys
from pathlib import Path

import pytest
from selenium import webdriver

sys.path.insert(0, str(Path(__file__).resolve().parent))


@pytest.fixture
def driver():

    driver = webdriver.Chrome()

    yield driver

    driver.quit()

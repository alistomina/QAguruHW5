import pytest
from selene import browser

@pytest.fixture(scope="function")
def setting_browser():
    browser.config.window_height = 1080
    browser.config.window_width = 1920
    browser.config.timeout=100

@pytest.fixture(scope="function")
def open_browser():
    browser.open('https://demoqa.com/automation-practice-form')

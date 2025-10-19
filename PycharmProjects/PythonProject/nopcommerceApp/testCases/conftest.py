import pytest
from selenium import webdriver

@pytest.fixture
def setup(browser):
    if browser == 'chrome':
        driver = webdriver.Chrome()
    elif browser == 'firefox':
        driver = webdriver.Firefox()
    else:
        # This is the crucial addition: If the browser is not chrome or firefox,
        # an error is raised, preventing the 'return driver' line from being reached
        # when 'driver' is undefined.
        raise ValueError(f"Unsupported browser: {browser}. Supported browsers are 'chrome' and 'firefox'.")
    yield driver

    # Teardown: This code runs AFTER the test function finishes.
    # This ensures the browser window and session are properly closed.
    driver.quit()



def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="chrome")

@pytest.fixture()
def browser(request): #this will return the browser value to setup method
    browser = request.config.getoption("browser")
    return browser

#pytest html report
# def pytest_configure(config):
#     config._metadata['Project Name'] = 'nop Commerce'
#     config._metadata['Module Name'] = 'Customers'
#     config._metadata['Tester'] = 'Anush'

@pytest.mark.optionalhook
def pytest_metadata(metadata):
    # ADDING custom metadata items
    metadata['Project Name'] = 'nop Commerce'
    metadata['Module Name'] = 'Customers'
    metadata['Tester'] = 'Anush'
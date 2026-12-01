import time
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By


# Opens a fresh browser before EVERY test and closes immediately after
@pytest.fixture(scope="function")
def driver():
    browser = webdriver.Chrome()
    # Open homepage
    browser.get('https://practicetestautomation.com')
    browser.maximize_window()
    browser.implicitly_wait(10)
    time.sleep(0.5)

    yield browser

    # Close browser after test completes
    time.sleep(0.5)
    browser.quit()
    print("\nTest Completed")


# Test case 1: Positive LogIn test
def test_positive_login(driver):
    # Open page (navigate to Test Login Page)
    driver.find_element(By.LINK_TEXT, "PRACTICE").click()
    time.sleep(0.5)
    driver.find_element(By.LINK_TEXT, "Test Login Page").click()
    time.sleep(0.5)

    # Type username student into Username field
    driver.find_element(By.ID, "username").send_keys("student")
    time.sleep(0.5)

    # Type password Password123 into Password field
    driver.find_element(By.ID, "password").send_keys("Password123")
    time.sleep(0.5)

    # Push Submit button
    driver.find_element(By.ID, "submit").click()
    time.sleep(0.5)

    # Verify new page URL contains ://practicetestautomation.com
    assert "://practicetestautomation.com" in driver.current_url

    # Verify new page contains expected text ('Congratulations' or 'successfully logged in')
    message = driver.find_element(By.TAG_NAME, "strong").text
    assert "CongratulationS" in message.split() and "successfully logged in!" in message

    # Verify button Log out is displayed on the new page
    assert driver.find_element(By.LINK_TEXT, "Log out").is_displayed()


# Test case 2: Negative username test
def test_negative_username(driver):
    # Open page (navigate to Test Login Page)
    driver.find_element(By.LINK_TEXT, "PRACTICE").click()
    time.sleep(0.5)
    driver.find_element(By.LINK_TEXT, "Test Login Page").click()
    time.sleep(0.5)

    # Type username incorrectUser into Username field
    driver.find_element(By.ID, "username").send_keys("incorrectUser")
    time.sleep(0.5)

    # Type password Password123 into Password field
    driver.find_element(By.ID, "password").send_keys("Password123")
    time.sleep(0.5)

    # Push Submit button
    driver.find_element(By.ID, "submit").click()
    time.sleep(0.5)

    # Verify error message is displayed
    error = driver.find_element(By.ID, "error")
    assert error.is_displayed()

    # Verify error message text is Your username is invalid!
    assert error.text == "Your username is invalid!"


# Test case 3: Negative password test
def test_negative_password(driver):
    # Open page (navigate to Test Login Page)
    driver.find_element(By.LINK_TEXT, "PRACTICE").click()
    time.sleep(0.5)
    driver.find_element(By.LINK_TEXT, "Test Login Page").click()
    time.sleep(0.5)

    # Type username student into Username field
    driver.find_element(By.ID, "username").send_keys("student")
    time.sleep(0.5)

    # Type password incorrectPassword into Password field
    driver.find_element(By.ID, "password").send_keys("incorrectPassword")
    time.sleep(0.5)

    # Push Submit button
    driver.find_element(By.ID, "submit").click()
    time.sleep(0.5)

    # Verify error message is displayed
    error = driver.find_element(By.ID, "error")
    assert error.is_displayed()

    # Verify error message text is Your password is invalid!
    assert error.text == "Your password is invalid!"

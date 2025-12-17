from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import os

base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
screenshot_dir = os.path.join(base_dir, "screenshots")

if not os.path.exists(screenshot_dir):
    os.makedirs(screenshot_dir)

options = UiAutomator2Options()
options.platform_name = "Android"
options.device_name = "Android Emulator"
options.automation_name = "UiAutomator2"
options.app_package = "com.google.android.calculator"
options.app_activity = "com.android.calculator2.Calculator"
options.no_reset = True

driver = webdriver.Remote(
    command_executor="http://127.0.0.1:4723",
    options=options
)

wait = WebDriverWait(driver, 15)

wait.until(EC.presence_of_element_located(
    (AppiumBy.ID, "com.google.android.calculator:id/digit_7")
)).click()

wait.until(EC.presence_of_element_located(
    (AppiumBy.ID, "com.google.android.calculator:id/op_add")
)).click()

wait.until(EC.presence_of_element_located(
    (AppiumBy.ID, "com.google.android.calculator:id/digit_8")
)).click()

wait.until(EC.presence_of_element_located(
    (AppiumBy.ID, "com.google.android.calculator:id/eq")
)).click()

result = wait.until(
    EC.presence_of_element_located(
        (AppiumBy.ID, "com.google.android.calculator:id/result_final")
    )
)

print("Addition Result:", result.text)
assert result.text == "15"

driver.save_screenshot(os.path.join(screenshot_dir, "test1_addition.png"))

clear_btn = wait.until(
    EC.presence_of_element_located(
        (AppiumBy.ID, "com.google.android.calculator:id/clr")
    )
)
clear_btn.click()

driver.save_screenshot(os.path.join(screenshot_dir, "test2_clear.png"))

wait.until(EC.presence_of_element_located(
    (AppiumBy.ID, "com.google.android.calculator:id/digit_7")
)).click()

wait.until(EC.presence_of_element_located(
    (AppiumBy.ID, "com.google.android.calculator:id/op_mul")
)).click()

wait.until(EC.presence_of_element_located(
    (AppiumBy.ID, "com.google.android.calculator:id/digit_8")
)).click()

wait.until(EC.presence_of_element_located(
    (AppiumBy.ID, "com.google.android.calculator:id/eq")
)).click()

result = wait.until(
    EC.presence_of_element_located(
        (AppiumBy.ID, "com.google.android.calculator:id/result_final")
    )
)

print("Multiplication Result:", result.text)
assert result.text == "56"

driver.save_screenshot(os.path.join(screenshot_dir, "test3_multiplication.png"))

time.sleep(2)
driver.quit()

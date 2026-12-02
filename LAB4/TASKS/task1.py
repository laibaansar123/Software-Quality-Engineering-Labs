from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://demoqa.com/alerts")

# Simple Alert
driver.find_element(By.ID, "alertButton").click()
time.sleep(2)

alert = driver.switch_to.alert
print("Simple Alert:", alert.text)
alert.accept()

time.sleep(2)

# Confirmation Alert
driver.find_element(By.ID, "confirmButton").click()
time.sleep(2)

alert = driver.switch_to.alert
print("Confirmation Alert:", alert.text)
alert.accept()

time.sleep(2)

# Prompt Alert
driver.execute_script("window.scrollTo(0, 400)")
time.sleep(2)

button = driver.find_element(By.ID, "promtButton")
driver.execute_script("arguments[0].click();", button)
time.sleep(2)

alert = driver.switch_to.alert
print("Prompt Alert:", alert.text)

alert.send_keys("Laiba")
alert.accept()

time.sleep(5)

driver.quit()


from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://demoqa.com/dynamic-properties")

time.sleep(7)

button = driver.find_element(By.ID, "enableAfter")

driver.execute_script("arguments[0].scrollIntoView();", button)

button.click()
print("Button clicked successfully")

element = driver.find_element(By.ID, "visibleAfter")
print("Element:", element.text)

driver.quit()


from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://demoqa.com/select-menu")

driver.maximize_window()
time.sleep(3)

dropdown = driver.find_element(By.ID, "oldSelectMenu")

dropdown.send_keys("Blue")
print("Selected by text:", dropdown.get_attribute("value"))

dropdown.send_keys("Green")
print("Selected by index:", dropdown.get_attribute("value"))

dropdown.send_keys("Red")
print("Selected by value:", dropdown.get_attribute("value"))

time.sleep(2)
driver.quit()

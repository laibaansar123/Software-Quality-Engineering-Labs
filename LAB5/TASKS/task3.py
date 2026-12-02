from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://demoqa.com/dynamic-properties")

time.sleep(5)

button1 = driver.find_element(By.ID, "enableAfter")
button1.click()
print("Button 1 clicked")

button2 = driver.find_element(By.ID, "colorChange")
button2.click()
print("Button 2 clicked")

button3 = driver.find_element(By.ID, "visibleAfter")
print("Button 3 visible")

driver.quit()
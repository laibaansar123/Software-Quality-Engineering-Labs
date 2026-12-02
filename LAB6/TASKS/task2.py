
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://www.google.com")

driver.maximize_window()
time.sleep(2)

header = driver.find_element(By.ID, "gb")
header.screenshot("header.png")

print("Header Screenshot Saved")

driver.quit()

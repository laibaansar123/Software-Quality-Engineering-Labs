
from selenium import webdriver
import time

driver = webdriver.Chrome()

driver.get("https://www.google.com")
print("Website 1:", driver.title)
print(driver.current_url)
time.sleep(2)

driver.get("https://www.wikipedia.org")
print("Website 2:", driver.title)
print(driver.current_url)
time.sleep(2)

driver.get("https://www.python.org")
print("Website 3:", driver.title)
print(driver.current_url)
time.sleep(2)

driver.back()
time.sleep(2)

driver.back()
time.sleep(2)
print("After Back:", driver.title)

driver.forward()
time.sleep(2)
print("After Forward:", driver.title)

driver.quit()

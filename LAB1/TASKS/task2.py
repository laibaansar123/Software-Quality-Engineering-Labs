
from selenium import webdriver
import time

driver = webdriver.Chrome()

driver.get("https://www.google.com")
time.sleep(2)

driver.get("https://www.wikipedia.org")
time.sleep(2)

driver.get("https://www.python.org")
time.sleep(2)

driver.back()
driver.back()
print("After Back:", driver.title)

driver.forward()
print("After Forward:", driver.title)

driver.quit()

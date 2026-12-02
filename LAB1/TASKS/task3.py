
from selenium import webdriver

driver = webdriver.Chrome()

driver.get("https://www.google.com")

print("Before Refresh:", driver.title)

driver.refresh()

print("After Refresh:", driver.title)

driver.quit()

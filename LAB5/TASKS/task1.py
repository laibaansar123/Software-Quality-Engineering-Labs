
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.implicitly_wait(10)

driver.get("https://demoqa.com/dynamic-properties")

btn = driver.find_element(By.ID, "enableAfter")

print("Button text:", btn.text)

driver.quit()

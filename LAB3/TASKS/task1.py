from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://demoqa.com/automation-practice-form")

first = driver.find_element(By.ID, "firstName")
last = driver.find_element(By.ID, "lastName")
email = driver.find_element(By.ID, "userEmail")
mobile = driver.find_element(By.ID, "userNumber")

first.send_keys("Laiba")
last.send_keys("Ansar")
email.send_keys("ansarlaiba123@gmail.com")
mobile.send_keys("0358204892")

gender = driver.find_element(By.ID, "gender-radio-1")
driver.find_element(By.XPATH, "//label[@for='gender-radio-1']").click()

print("First name :", first.get_attribute("value"))
print("Last name  :", last.get_attribute("value"))
print("Email      :", email.get_attribute("value"))
print("Mobile     :", mobile.get_attribute("value"))
print("Female selected:", gender.is_selected())

time.sleep(2)
driver.quit()

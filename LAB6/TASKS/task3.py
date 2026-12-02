
import unittest
from selenium import webdriver

class ScreenshotTest(unittest.TestCase):

    def test_page(self):
        driver = webdriver.Chrome()
        driver.get("https://www.google.com")

        if "Wrong" not in driver.title:
            driver.save_screenshot("failure.png")
            print("Screenshot Saved")
        else:
            print("Test Passed")

        driver.quit()

if __name__ == "__main__":
    unittest.main()

# Lab 06 - Task 17: Header Screenshot

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

print("Name: Irteza Haider")
print("ID: BSE-24F-654")
print("Lab 06 - Task 17")
print("-" * 30)

driver = webdriver.Chrome()

try:
    driver.get("https://www.python.org")
    driver.maximize_window()

    # Wait until the website header is available
    header = WebDriverWait(driver, 15).until(
        EC.presence_of_element_located((By.ID, "header"))
    )

    # Save only the header element as an image
    header.screenshot("website_header.png")
    print("Header screenshot saved: website_header.png")

finally:
    driver.quit()

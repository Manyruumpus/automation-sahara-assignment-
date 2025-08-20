import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

options = Options()
options.add_argument("--start-maximized")
options.add_experimental_option("excludeSwitches", ["enable-automation"])
options.add_experimental_option('useAutomationExtension', False)
options.add_argument("--disable-blink-features=AutomationControlled")

service = ChromeService()
driver = webdriver.Chrome(service=service, options=options)
wait = WebDriverWait(driver, 20)

try:
    time.sleep(2)
    driver.get("https://www.amazon.in/")

    search_box = wait.until(EC.presence_of_element_located((By.ID, "twotabsearchtextbox")))
    search_box.send_keys("headphones")
    search_box.send_keys(Keys.RETURN)

    first_result_selector = "div[data-component-type='s-search-result']"
    first_result = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, first_result_selector)))
    first_result.click()
    
    add_to_cart_button = wait.until(EC.element_to_be_clickable((By.ID, "add-to-cart-button")))
    add_to_cart_button.click()

    time.sleep(5)

finally:
    driver.quit()
    print("Script finished and browser closed.")

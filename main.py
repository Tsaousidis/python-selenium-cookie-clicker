
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
from time import sleep, time as current_time

# Initialize Chrome with detach option
chrome_cfg = webdriver.ChromeOptions()
chrome_cfg.add_experimental_option("detach", True)
bot = webdriver.Chrome(options=chrome_cfg)

# Open Cookie Clicker
bot.get("https://ozh.github.io/cookieclicker/")
sleep(3)  # Allow page assets to load

# Try to set language to English if selector exists
try:
    english_option = bot.find_element(By.ID, "langSelect-EN")
    english_option.click()
    sleep(2)
except NoSuchElementException:
    pass  # Language already set or selector not shown

# Locate the main cookie element
big_cookie = bot.find_element(By.ID, "bigCookie")

# Timing configuration
purchase_delay = 5
next_purchase_check = current_time() + purchase_delay
stop_at = current_time() + 300  # Run for 5 minutes

while True:
    # Continuous cookie clicking
    big_cookie.click()

    # Periodically attempt to buy upgrades
    if current_time() >= next_purchase_check:
        try:
            # Read current cookie count
            cookie_label = bot.find_element(By.ID, "cookies").text
            cookie_amount = int(cookie_label.split()[0].replace(",", ""))

            # Fetch all shop products
            store_products = bot.find_elements(By.CSS_SELECTOR, "div[id^='product']")
            store_products.reverse()  # Check most expensive items first

            # Purchase the best affordable item
            for product in store_products:
                if "enabled" in product.get_attribute("class"):
                    product.click()
                    print(f"Purchased upgrade: {product.get_attribute('id')}")
                    break

        except (NoSuchElementException, ValueError):
            pass  # Ignore temporary read/parsing issues

        # Schedule next purchase attempt
        next_purchase_check = current_time() + purchase_delay

    # Exit condition after time limit
    if current_time() >= stop_at:
        try:
            final_count = bot.find_element(By.ID, "cookies").text
            print("Final cookie count:", final_count)
        except NoSuchElementException:
            print("Final cookie count unavailable")
        break

import time
import json
import logging
import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

BASE_URL = "https://korter.kz/новостройки-астаны"
RAW_DATA_PATH = os.path.join(os.path.dirname(__file__), '../data/raw_data.json')
TARGET_COUNT = 110

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')
logger = logging.getLogger(__name__)


def get_driver():
    options = Options()
    #options.add_argument("--headless")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument(
        "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/110.0.0.0 Safari/537.36")

    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    return driver


def scrape():
    driver = get_driver()
    data = []
    unique_links = set()
    page_number = 1

    SELECTOR_CARD_WRAPPER = "div[data-floating='false']"

    SELECTOR_NAME = ".sbofby8.tp17q72.thgmnay"
    SELECTOR_PRICE = ".s72pt8u.s48vbu3.sly5mwf"
    SELECTOR_ADDRESS = ".s120g2uq.tkwot82"
    SELECTOR_DEVELOPER = ".l2mz544.d17grsv2.i1732dl4.soawnjf.s1a7qzhf"
    SELECTOR_DISTRICT = ".g5zfum7.s25fpel"

    try:
        logger.info(f"Opening {BASE_URL}")
        driver.get(BASE_URL)
        wait = WebDriverWait(driver, 15)
        wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))

        while len(data) < TARGET_COUNT:
            logger.info(f"Processing Page {page_number}")
            time.sleep(3)

            cards = driver.find_elements(By.CSS_SELECTOR, SELECTOR_CARD_WRAPPER)
            logger.info(f"Found {len(cards)} cards on page {page_number}")

            for card in cards:
                if len(data) >= TARGET_COUNT:
                    break
                try:

                    try:
                        name = card.find_element(By.CSS_SELECTOR, SELECTOR_NAME).text
                    except:
                        name = None

                    try:
                        price_raw = card.find_element(By.CSS_SELECTOR, SELECTOR_PRICE).text
                    except:
                        price_raw = "Цена по запросу"

                    try:
                        address = card.find_element(By.CSS_SELECTOR, SELECTOR_ADDRESS).text
                    except:
                        address = None

                    try:
                        developer = card.find_element(By.CSS_SELECTOR, SELECTOR_DEVELOPER).text
                    except:
                        developer = "Не указан"

                    try:
                        district = card.find_element(By.CSS_SELECTOR, SELECTOR_DISTRICT).text
                    except:
                        district = None

                    try:
                        link_el = card.find_element(By.TAG_NAME, "a")
                        link = link_el.get_attribute('href')
                    except:
                        link = None

                    if link and link not in unique_links:
                        unique_links.add(link)

                        record = {
                            "name": name,
                            "address": address,
                            "price_raw": price_raw,
                            "developer": developer,
                            "district": district,
                            "link": link
                        }
                        data.append(record)
                        print(f"{name} | {price_raw} | {developer}")

                except Exception as e:
                    # logger.warning(f"Error parsing card: {e}")
                    continue

            logger.info(f"Total scraped so far: {len(data)}")

            if len(data) >= TARGET_COUNT:
                break

            try:
                next_buttons_svgs = driver.find_elements(By.CSS_SELECTOR, "div[role='button'] svg")
                if next_buttons_svgs:
                    last_svg = next_buttons_svgs[-1]
                    next_button = last_svg.find_element(By.XPATH, "./..")
                    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", next_button)
                    time.sleep(1)
                    logger.info(f"Clicking Next Page")
                    next_button.click()
                    page_number += 1
                    time.sleep(2)
                else:
                    logger.warning("No pagination buttons found via CSS selector.")
                    break
            except Exception as e:
                logger.error(f"Pagination failed: {e}")
                break

    except Exception as e:
        logger.error(f"Global Error: {e}")
    finally:
        driver.quit()

    os.makedirs(os.path.dirname(RAW_DATA_PATH), exist_ok=True)
    with open(RAW_DATA_PATH, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

    logger.info(f"Saved {len(data)} items to {RAW_DATA_PATH}")


if __name__ == "__main__":
    scrape()
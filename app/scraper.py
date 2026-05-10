import json
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service

from webdriver_manager.chrome import ChromeDriverManager


URL = "https://www.shl.com/solutions/products/product-catalog/"


EXCLUDED_KEYWORDS = [
    "solution",
    "report",
    "bundle",
    "program"
]


def scrape_catalog():

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install())
    )

    driver.get(URL)

    time.sleep(5)

    links = driver.find_elements(By.TAG_NAME, "a")

    catalog = []

    seen = set()

    for link in links:

        try:

            name = link.text.strip()
            href = link.get_attribute("href")

            if not name or not href:
                continue

            if "/products/product-catalog/view/" not in href:
                continue

            # remove unwanted entries
            skip = False

            for word in EXCLUDED_KEYWORDS:

                if word in name.lower():

                    skip = True
                    break

            if skip:
                continue

            if href in seen:
                continue

            seen.add(href)

            assessment = {
                "name": name,
                "url": href,
                "test_type": "Unknown"
            }

            catalog.append(assessment)

        except Exception:
            pass

    driver.quit()

    with open("data/catalog.json", "w", encoding="utf-8") as file:

        json.dump(catalog, file, indent=4)

    print(f"Saved {len(catalog)} clean assessments")


if __name__ == "__main__":

    scrape_catalog()
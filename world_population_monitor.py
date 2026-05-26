"""
world_population_monitor.py

Description:
    Continuously fetches and displays the live world population count
    from The World Counts website until the user presses CTRL+C.

Author:
    Your Name

"""

import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException


WORLD_POPULATION_URL = (
    "https://www.theworldcounts.com/challenges/"
    "planet-earth/state-of-the-planet/world-population-clock-live"
)

POPULATION_XPATH = "//div[contains(@class,'counter-ticker')]"


def launch_browser():
    """
    Launch Chrome browser instance.

    Returns:
        webdriver.Chrome: Active browser session
    """
    return webdriver.Chrome()


def get_population_count(driver):
    """
    Extract world population count using XPath.

    Args:
        driver (webdriver.Chrome): Active browser session

    Returns:
        str: Population count

    Raises:
        NoSuchElementException:
            If the population element cannot be located.
    """
    population_element = driver.find_element(
        By.XPATH,
        POPULATION_XPATH
    )

    return population_element.text.strip()


def monitor_population():
    """
    Open webpage and continuously display
    population count until CTRL+C is pressed.
    """

    driver = launch_browser()

    try:
        driver.get(WORLD_POPULATION_URL)

        print("World Population Monitor Started")
        print("Press CTRL+C to stop\n")

        time.sleep(5)

        while True:
            population = get_population_count(driver)
            print(f"\rCurrent Population: {population}",
                  end="",
                  flush=True)

            time.sleep(1)

    except KeyboardInterrupt:
        print("\nMonitoring stopped by user.")

    finally:
        driver.quit()


if __name__ == "__main__":
    monitor_population()
import subprocess, time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

subprocess.run('netsh wlan connect interface="Wi-Fi" name="HotSpot - UI"', shell=True)
time.sleep(1)

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://sso.ui.ac.id/")
time.sleep(1)

driver.find_element(By.ID, "username").send_keys("summer86")
driver.find_element(By.ID, "password").send_keys("SummerR86@12")
driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
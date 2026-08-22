import time

from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys

mon = "September 2026"
dat = "Fri Sep 25 2026"

s = Service(r"C:\pythondrivers\edgedriver_win64\msedgedriver.exe")
d = webdriver.Edge(service=s)
wait = WebDriverWait(d, 10)

d.get("https://www.makemytrip.com/")
d.maximize_window()
time.sleep(10)
close = d.find_elements(By.XPATH, "//span[@data-cy='closeModal']")
#login popup
if close:
    close[0].click()
wait.until(EC.element_to_be_clickable((By.XPATH, "//p[@data-cy='departureDate']"))).click()
while True:
    current_month = wait.until(EC.visibility_of_element_located((By.XPATH, "(//div[@class='DayPicker-Caption'])[1]"))).text
    print(current_month)
    if current_month == mon:
        wait.until(EC.element_to_be_clickable((By.XPATH, f"//div[@aria-label='{dat}']"))).click()
        break
    else:
        wait.until(EC.element_to_be_clickable((By.XPATH, "//span[contains(@class,'DayPicker-NavButton') and @aria-label='Next Month']"))).click()
time.sleep(10)

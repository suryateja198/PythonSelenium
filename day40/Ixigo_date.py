import time

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC

mon = "September 2026"
dat = "September 25, 2026"

s = Service(r"C:\pythondrivers\edgedriver_win64\msedgedriver.exe")
d = webdriver.Edge(service=s)
wait = WebDriverWait(d, 10)

d.get("https://www.ixigo.com/")
d.maximize_window()
v=d.find_element(By.XPATH,"//p[@class='body-sm text-xl text-secondary' and normalize-space()='Trains']")

act=ActionChains(d)
# act.key_down(Keys.CONTROL).click(v).key_up(Keys.CONTROL)
# d.switch_to.window("Tab")
# time.sleep(5)
button=Keys.CONTROL+Keys.TAB
act.send_keys(button).perform()
time.sleep(6)



# wait.until(EC.element_to_be_clickable((By.XPATH, "//p[contains(@data-testid,'departureDate')]"))).click()
#
# while True:
#     current_month = wait.until(EC.visibility_of_element_located((By.XPATH, "(//span[contains(@class,'react-calendar__navigation__label__labelText')])[1]"))).text
#     # print(current_month)
#     if current_month == mon:
#         wait.until(EC.element_to_be_clickable((By.XPATH, f"//abbr[@aria-label='{dat}']"))).click()
#         break
#     else:
#         wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'›')]"))).click()
# time.sleep(5)

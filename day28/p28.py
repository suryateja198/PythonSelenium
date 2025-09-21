import time
from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
s=Service(r"C:\pythondrivers\edgedriver_win64\msedgedriver.exe")
d=webdriver.Edge(service=s)

d.get("https://testautomationpractice.blogspot.com/")

d.find_element(By.XPATH,"//input[@id='Wikipedia1_wikipedia-search-input']").send_keys("ram")
d.find_element(By.XPATH,"//input[@type='submit']").click()

wait = WebDriverWait(d, 10)
r = wait.until(
    EC.presence_of_all_elements_located((By.XPATH, "//div[@id='Wikipedia1_wikipedia-search-results']//a"))
)
for i in r:
    print(i.text)
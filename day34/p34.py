import time

import requests as requests
from selenium import webdriver
from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By


s = Service(r"C:\pythondrivers\edgedriver_win64\msedgedriver.exe")
d = webdriver.Edge(service=s)
d.implicitly_wait(10)
d.get("https://www.toolsqa.com/selenium-webdriver/find-broken-links-in-selenium/")
e=d.find_elements(By.XPATH,"//a")
print(len(e))
c=0
no_of_val=0
for i in e:
    a= i.get_attribute("href")
    re=requests.head(a)
    if re.status_code >400:
        print("it is not valid")
        c=c+1
    else:
        print("it is valid")
        no_of_val+=1

print("valid links: ",c)
print("invalid links: ",no_of_val )

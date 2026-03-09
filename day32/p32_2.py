import time

from selenium import webdriver
from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By

s=Service(r"C:\pythondrivers\edgedriver_win64\msedgedriver.exe")
d=webdriver.Edge(service=s)
d.implicitly_wait(10)
d.get("https://www.hyrtutorials.com/p/frames-practice.html")
d.maximize_window()
frm=d.find_elements(By.TAG_NAME,"iframe")
print(len(frm))
c=0
d=0
r=0
for i in frm:

    if i.get_attribute("name") != "":
        print("name:")
        print(i.get_attribute("name"))
        c=c+1
    elif i.get_attribute("id") != "":
        print(i.get_attribute("id"))
        d=d+1
    else:
        r=r+1
print("no of name contains frames: ", c)
print("no of id contains frames: ", d)
print("no of remaining frames: ", r)



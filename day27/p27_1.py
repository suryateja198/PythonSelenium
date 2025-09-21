from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By

s=Service(r"C:\pythondrivers\edgedriver_win64\msedgedriver.exe")
d=webdriver.Edge(service=s)

d.get("https://testautomationpractice.blogspot.com/")
d.maximize_window()

noofc=len(d.find_elements(By.XPATH,"//table[@name='BookTable']//th"))
noofr=len(d.find_elements(By.XPATH,"//table[@name='BookTable']//tr"))



for i in range(2,noofr+1):
    for j in range(1,noofc+1):
        data=d.find_element(By.XPATH,f"//table[@name='BookTable']//tr[{i}]//td[{j}]").text
        print(data,end=' ')
    print()

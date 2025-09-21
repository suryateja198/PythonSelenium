import time

from selenium import webdriver
from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By

s=Service(r"C:\pythondrivers\edgedriver_win64\msedgedriver.exe")
d=webdriver.Edge(service=s)
d.implicitly_wait(10)
d.get("https://www.tutorialspoint.com/selenium/practice/frames.php")
d.maximize_window()
d.
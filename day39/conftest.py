import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service

@pytest.fixture()
def driver():
    s=Service(r"C:\pythondrivers\chromedriver-win64\chromedriver.exe")
    d=webdriver.Chrome(service=s)
    yield d
    d.quit()
import time
from selenium import webdriver
class Test_chrome:
    def test_m1(self):
        from selenium.webdriver.chrome.service import Service
        self.s=Service(r"C:\pythondrivers\chromedriver-win64\chromedriver.exe")
        self.d=webdriver.Chrome(service=self.s)
        self.d.implicitly_wait(10)
        self.d.get("https://testautomationpractice.blogspot.com/")
        self.d.maximize_window()
        time.sleep(2)
        self.d.quit()
class Test_edge:
    def test_m2(self):
        from selenium.webdriver.edge.service import Service
        self.s = Service(r"C:\pythondrivers\edgedriver_win64\msedgedriver.exe")
        self.d = webdriver.Edge(service=self.s)
        self.d.implicitly_wait(10)
        self.d.get("https://testautomationpractice.blogspot.com/")
        self.d.maximize_window()
        time.sleep(2)
        self.d.quit()

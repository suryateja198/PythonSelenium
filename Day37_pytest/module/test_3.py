import time
import pytest
from pytest_dependency import depends
from selenium import webdriver
class Test_chrome:
    # @pytest.mark.dependency(name='n')
    @pytest.mark.f1
    def test_m1(self):
        # from selenium.webdriver.chrome.service import Service
        # self.s=Service(r"C:\pythondrivers\chromedriver-win64\chromedriver.exe")
        # self.d=webdriver.Chrome(service=self.s)
        # self.d.implicitly_wait(10)
        # self.d.get("https://testautomationpractice.blogspot.com/")
        # self.d.maximize_window()
        # time.sleep(2)
        # self.d.quit()
        print("hello m1")
        assert True==True

    @pytest.mark.f1
    # @pytest.mark.dependency(name='n2',depends=["n"])
    def test_m2(self):
        print("this is m2")

    @pytest.mark.f2
    # @pytest.mark.dependency(depends=["n2"])
    def test_m3(self):
        print("this is m3")







# class Test_edge:
#     def test_m2(self):
#         from selenium.webdriver.edge.service import Service
#         self.s = Service(r"C:\pythondrivers\edgedriver_win64\msedgedriver.exe")
#         self.d = webdriver.Edge(service=self.s)
#         self.d.implicitly_wait(10)
#         self.d.get("https://testautomationpractice.blogspot.com/")
#         self.d.maximize_window()
#         time.sleep(2)
#         self.d.quit()

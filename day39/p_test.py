import pytest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class Test_1:
    @pytest.mark.parametrize("user, pwd",[('Admin','admin123'),('student','Password123')])
    def test_m1(self,driver,user,pwd):
        w=WebDriverWait(driver,10)
        driver.get("https://practicetestautomation.com/practice-test-login/")
        driver.maximize_window()
        time.sleep(2)
        w.until(EC.presence_of_element_located((By.XPATH,"//input[@id='username']")))
        driver.find_element(By.XPATH,"//input[@id='username']").send_keys(user)
        driver.find_element(By.XPATH,"//input[@id='password']").send_keys(pwd)
        driver.find_element(By.XPATH,"//button[@id='submit']").click()
        time.sleep(3)

        try:
            assert 'Logged In Successfully' in driver.page_source
            print("login is successed")
        except:
            assert 'Your username is invalid!' in driver.page_source
            print("login is failed")


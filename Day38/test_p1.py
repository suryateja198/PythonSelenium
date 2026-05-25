import time

import pytest

class Test_A:
    def test_m1(self,driver):
        print('hello this is m1 method')
        driver.get("https://www.facebook.com/")
        time.sleep(2)
class Test_B:
    def test_m2(self,driver):
        print('hello this is m2 method')
        driver.get("https://www.youtube.com/")
        time.sleep(2)
@pytest.mark.skip
class Test_C:
    def test_m3(self,driver):
        print('hello this is m3 method')
        driver.get("https://www.amazon.in/")
        driver.maximize_window()
        time.sleep(2)
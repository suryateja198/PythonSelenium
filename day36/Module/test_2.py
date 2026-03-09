import pytest

class Test_2:
    @pytest.mark.third
    def test2(self,setup):
        print("this is test2 ")

    @pytest.mark.fourth
    def test2_1(self,setup):
        print("this is test2_1")
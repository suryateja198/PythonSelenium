import pytest

class Test_1:
    # @pytest.fixture()
    # def setup(self):
    #     print("this is starting page")
    @pytest.mark.first
    def test1(self,setup):
        print("this is test1 ")
    @pytest.mark.second
    def test1_1(self,setup):
        print("this is test1_1")
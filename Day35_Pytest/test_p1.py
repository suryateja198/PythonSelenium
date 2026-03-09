import pytest

class Test1:

    @pytest.fixture()
    def setup(self):
        print("starting the page")
    def testm1(self,setup):
        print("hello world m1")
    def testm2(self,setup):
        print("hello world m2")

import pytest
class Test_3:
    @pytest.mark.run(order=1)
    def test3(self,setup):
        print("this is testA ")

    @pytest.mark.run(order=2)
    def testC(self, setup):
        print("this is testC ")

    @pytest.mark.run(order=3)
    def testD(self, setup):
        print("this is testD")

    @pytest.mark.run(order=4)
    def testB(self,setup):
        print("this is testB")


import pytest
class Test_A:
    @pytest.mark.order(4)
    def test_m1(self, setup):
        print("hello this is m1 method")
        assert True == True

    @pytest.mark.order(2)
    def test_m2(self,setup):
        print("hello this is m2 method")
        assert True == True

    @pytest.mark.order(3)
    def test_m3(self):
        print("hello this is m3 method")
        assert True == True

    @pytest.mark.order(1)
    def test_m4(self):
        print("hello this is m4 method")
        assert True == True

#
# These are from different plugins:
#
# order → from pytest-order
# run(order=...) → from pytest-ordering








# import pytest
# class Test_A:
#     @pytest.mark.run(order=4)
#     def test_m1(self, setup):
#         print("hello this is m1 method")
#         assert True == True
#
#     @pytest.mark.run(order=2)
#     def test_m2(self,setup):
#         print("hello this is m2 method")
#         assert True == True
#
#     @pytest.mark.run(order=3)
#     def test_m3(self, setup):
#         print("hello this is m3 method")
#         assert True == True
#
#     @pytest.mark.run(order=1)
#     def test_m4(self,setup):
#         print("hello this is m4 method")
#         assert True == True
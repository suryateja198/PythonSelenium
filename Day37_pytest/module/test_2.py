import pytest

class Test_2:
    @pytest.mark.order(2)
    @pytest.mark.dependency(depends=['h'])
    def test_f1(self):
        print('f1 method')
        assert True==True
    @pytest.mark.order(1)
    @pytest.mark.dependency(name="h")
    def test_f2(self):
        print('f2 method')
        assert True == True
    @pytest.mark.order(3)
    def test_f3(self):
        print('f3 method')
        assert True == True


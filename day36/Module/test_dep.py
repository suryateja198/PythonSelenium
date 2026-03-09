import pytest
class Test:
    @pytest.mark.dependency()
    def test_m1(self):
        print("start page")
        assert True


    @pytest.mark.dependency(depends=['Test::test_m1'])
    def test_m2(self):
        print("login page")
        assert False

    @pytest.mark.dependency(depends=['Test::test_m2',])
    def test_m3(self):
        print("succesful working")

    @pytest.mark.dependency(depends=['Test::test_m2', ])
    def test_m4(self):
        print("logout page")

    @pytest.mark.dependency(depends=['Test::test_m2', ])
    def test_m5(self):
        print("end page")

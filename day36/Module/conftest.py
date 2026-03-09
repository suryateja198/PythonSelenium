import pytest
@pytest.fixture()
def setup():
    print('this is starting page')
    yield
    print("this is ending page")
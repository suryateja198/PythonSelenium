import pytest
@pytest.fixture()
def setup():
    print("launching the browser")
    yield
    print("closing the browser")
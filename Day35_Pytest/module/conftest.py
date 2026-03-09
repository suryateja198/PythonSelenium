import pytest
@pytest.fixture()
def setup():
    print("starting the page")
    yield
    print("ending the page")
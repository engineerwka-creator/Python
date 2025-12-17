import test_mean_pytest

@pytest.fixture
def user():
    return {"name": "Admin", "role": "root"}

def test_role(user):
    assert user["role"] == "root"

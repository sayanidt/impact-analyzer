from user import get_user

def test_user():
    assert get_user()["name"] == "Sayani"

from payment import process_payment

def test_payment():
    assert process_payment(100) == "Success"

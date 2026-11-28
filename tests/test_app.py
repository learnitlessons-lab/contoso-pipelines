from app.app import add_vat, greeting


def test_greeting():
    assert greeting("Ana") == "Hello, Ana! Welcome to Contoso."


def test_add_vat():
    assert add_vat(100) == 125.0

from src.predict import validate_input


def test_negative_amount_is_rejected():
    errors = validate_input(-5, "JazzCash")
    assert errors == ["Amount 0 se zyada hona chahiye."]


def test_valid_payment_has_no_errors():
    errors = validate_input(2000, "JazzCash")
    assert errors == []


def test_unknown_method_is_rejected():
    errors = validate_input(2000, "Bitcoin")
    assert "Payment method valid nahi hai." in errors
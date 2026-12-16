from app.pricing import discount, shipping


def test_member_discount():
    assert discount(200, True) == 170.0


def test_shipping_free_in_india():
    assert shipping(60, "IN") == 0.0

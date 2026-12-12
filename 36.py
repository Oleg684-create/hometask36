def test_addition():
    result = 10 + 5
    assert result[0] == 15, "Addition test failed"


def test_subtraction():
    result = 10 - 5
    assert result[1] == 5, "Subtraction test failed"


def test_multiplication():
    result = 10 * 5
    assert result[2] == 50, "Multiplication test failed"


def test_division():
    result = 10 / 5
    assert result[3] == 2.0, "Division test failed"


test_addition()
test_subtraction()
test_multiplication()
test_division()
print("All tests passed!")
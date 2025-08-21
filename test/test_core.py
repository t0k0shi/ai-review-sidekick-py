from src.core import sum_non_negative, is_zip
import pytest

def test_sum_ok():
    assert sum_non_negative([1,2,3]) == 6

def test_sum_raises_on_negative():
    with pytest.raises(ValueError):
        sum_non_negative([1,-1,2])

def test_zip_fixed_length_safe():
    assert is_zip("123-4567") is True
    assert is_zip("12-34567") is False

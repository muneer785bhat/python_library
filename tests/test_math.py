import pytest
from mylibrary.math_utils import add,divide

def test_add():
    assert add(2,3)==5

    def test_divide():
        assert divide(6,2)==3
        
    def test_divide_by_zero():
        with pytest.reaises(ValueError):
            divide(5,0)
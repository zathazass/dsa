'''
Problem Statement:
Reverse th given array in-place.
'''
import pytest
from src.array import reverse

def test_reverse_an_array() -> None:
    nums = [1,2,3,4,5,6]
    reverse(nums)

    assert nums == [6,5,4,3,2,1]
    
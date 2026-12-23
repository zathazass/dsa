'''
Problem Statement: 
Write a function to find the third largest element in a given array of integers.
If it doesn't exist, return -1
'''

import pytest
from src.array import get_third_largest


@pytest.mark.parametrize(
    'nums, expected',
    [
        ([], -1),
        ([1], -1),
        ([0,1], -1),
        ([1,2,3], 1),
        ([6,5,3,2], 3)
    ]
)
def test_get_third_largest(nums: list[int], expected: int) -> None:
    assert get_third_largest(nums) == expected
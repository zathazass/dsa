'''
Problem Statement: 
Write a function to find the second largest element in a given array of integers.
If it doesn't exist, return -1
'''

import pytest
from src.array import get_second_largest


@pytest.mark.parametrize(
    'nums, expected',
    [
        ([], -1),
        ([1], -1),
        ([0,1], 0),
        ([0,2,1], 1),
        ([0,2,1,4], 2),
        ([0,2,1,4,5,3], 4),
    ]
)
def test_get_second_largest(nums: list[int], expected: int) -> None:
    result = get_second_largest(nums)

    assert result == expected
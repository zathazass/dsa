'''
Problem Statement:
Remove duplicates from a sorted array in-place.
Return the new length.
'''
import pytest
from src.array import remove_duplicates

@pytest.mark.parametrize(
        "nums, expected",
        [
            ([], 0),
            ([1], 1),
            ([1,1], 1),
            ([1,1,2,3,3,3,4,4,5,6,7,7,8], 8)
        ]
)
def test_remove_duplicates(nums: list[int], expected:int) -> None:
    length = remove_duplicates(nums)

    assert length == expected
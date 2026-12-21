

def get_second_largest(nums: list[int]) -> int:
    if len(nums) < 2: return -1

    largest = second = -1
    for i in nums:
        if i > largest:
            second = largest 
            largest = i
        if i > second and i != largest:
            second = i
    return second


def reverse(nums: list[int]) -> None:
    length = len(nums)
    if length < 2: return

    left = 0
    right = length - 1

    while left < right:
        nums[left], nums[right] = nums[right], nums[left]
        left += 1
        right -= 1
        
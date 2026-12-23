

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


def remove_duplicates(nums: list[int]) -> int:
    length = len(nums)
    if length == 0: return 0
    if length < 2: return 1

    i = 0
    j = 1

    while j < length:
        if nums[j] != nums[i]:
            i += 1
            nums[i] = nums[j]
        j += 1
    return i + 1


def get_third_largest(nums: list[int]) -> int:
    length = len(nums)
    if length < 3:
        return -1

    largest = second = third = -1
    for i in nums:
        if i > largest:
            third = second
            second = largest
            largest = i

        if i > second and i != largest:
            third = second
            second = i

        if i > third and largest != i and second != i:
            third = i

    return third
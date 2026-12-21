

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
def binary_search(nums: list, target: object) -> int:
    if not isinstance(nums, list):
        raise TypeError("нужен список")

    left = 0
    right = len(nums) - 1

    while left <= right:
        mid = (left + right) // 2
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1

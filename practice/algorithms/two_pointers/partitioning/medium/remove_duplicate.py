def remove_duplicates(nums):
    n = len(nums)
    if n < 2:
        return n
    slow = 1
    for fast in range(1, n):
        if nums[slow - 1] != nums[fast]:
            nums[slow] = nums[fast]
            slow += 1
    return slow 

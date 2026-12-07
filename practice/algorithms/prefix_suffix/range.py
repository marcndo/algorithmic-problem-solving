def brute_force(nums):
    result = []
    n = len(nums)
    for i in range(n):
        max_val = min_val = nums[0]
        for j in range(i+1):
            if nums[j] > max_val:
                max_val = nums[j]
            if nums[j] < min_val:
                min_val = nums[j]
        result.append(max_val - min_val)
    return result


def optimal(nums):
    result = []
    if not nums:
        return []
    min_val = max_val = nums[0]
    for i in range(len(nums)):
        max_val = max(max_val, nums[i])
        min_val = min(min_val, nums[i])
        result.append(max_val - min_val)
    return result
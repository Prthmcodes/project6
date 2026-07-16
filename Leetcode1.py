def contains_duplicate(nums):
    seen = {}
    for num in nums:
        if num in seen:
            return True
        else:
            seen[num] = True
    return False

print(contains_duplicate([1,2,3,4,5]))
print(contains_duplicate([1,2,3,4,1]))

def two_sum(nums, target):
    seen = {}
    for index, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], index]
        else:
            seen[num] = index
    return []
print(two_sum([2, 7, 11, 15], 9))   # should print [0, 1]
print(two_sum([3, 2, 4], 6))         # should print [1, 2]
nums = {}
with open("day1_pt1_input.txt", "r") as file:
    for line in file:
        if int(line) in nums:
            nums[int(line)] += 1
        else:
            nums[int(line)] = 1


# Part 1
def getMax(nums):
    maxVal = (0, 0)
    for key in nums.keys():
        if nums[key] > maxVal[1]:
            maxVal = (key, nums[key])
    nums.pop(maxVal[0])
    return maxVal[0]


# Part 2
def getMin(nums):
    minVal = (2, 2)
    for key in nums.keys():
        if nums[key] <= minVal[1]:
            minVal = (key, nums[key])
    nums.pop(minVal[0])
    return minVal[0]

maxTotal = 1
minTotal = 1

for i in range(3):
    maxTotal *= getMax(nums)
    minTotal *= getMin(nums)

print(f"Max Total: {maxTotal}\nMin Total: {minTotal}")
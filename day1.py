nums = {}
with open("day1_pt1_input.txt", 'r') as file:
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

total = 1

for i in range(3):
    index = getMax(nums)
    print(index)
    total *= index
print(total)
with open("day1_pt1_input.txt", 'r') as file:
   nums = [int(line.strip()) for line in file]

# Initial solution
num_count = [0] * (max(nums) + 1)
for num in nums:
  num_count[num] += 1
  
total = 1

for i in range(3):
    index = num_count.index(max(num_count))
    total *= index
    num_count[index] = 0

print(total)
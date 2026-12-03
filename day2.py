# Part 1 - 3397
with open("day2_input.txt", "r") as file:
    robot_program = file.read().strip()
    road = "roygbv"
    prev = 0
    distance = 0
    for cmd in robot_program:
        index = road.index(cmd)
        print(f"Index: {index}, Prev: {prev}")
        temp = 0
        if index == prev:
            temp += 6
        elif index > prev:
            temp += index - prev
        else:
            temp += 6 - abs(index - prev)
        print(f"Distance: {temp}")
        distance += temp
        prev = index
    print(f"Total moves: {distance}")
# Part 1 - 3397
with open("day2_input.txt", "r") as file:
    robot_program = file.read().strip()
    road = "roygbv"
    prev = 0
    distance = 0
    for cmd in robot_program:
        index = road.index(cmd)
        temp = 0
        if index == prev:
            temp += 6
        elif index > prev:
            temp += index - prev
        else:
            temp += 6 - abs(index - prev)
        distance += temp
        prev = index
    print(f"Distance traveled: {distance}")
    
# Part 2 - 5515
with open("day2_input.txt", "r") as file:
    robot_program = file.read().strip()
    road = "roygbv"
    order = {"r": 1, "v": 2, "b": 3, "g": 4, "y": 5, "o": 6}
    robot_program = sorted(robot_program, key=lambda x: order.get(x))
    prev = 0
    distance = 0
    for cmd in robot_program:
        index = road.index(cmd)
        temp = 0
        if index == prev:
            temp += 6
        elif index > prev:
            temp += index - prev
        else:
            temp += 6 - abs(index - prev)
        distance += temp
        prev = index
    print(f"Max distance traveled: {distance}")
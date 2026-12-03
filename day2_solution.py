with open('day2input.txt') as file:
    program = (str(file.read())).strip()

distances = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

position = 'r'
distance = 0

for direction in program:
    jump = (distances[direction] - distances[position]) % 6
    if jump == 0:
        jump = 6
    distance += jump
    position = direction
    
                    
print(distance)
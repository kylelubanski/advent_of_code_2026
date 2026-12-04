with open('day2input.txt') as file:
    program = (str(file.read())).strip()




def calcdistance(program):
    '''
    args: program (string)
    rets: distance travelled by robot
    does: calculates jump distance for each instruction in program, finds total
    distance
    '''
    # distance dictionary
    distances = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
    
    # initialize position and distance
    position = 'r'
    distance = 0

    for instruction in program:
        # safely handles a loop around sequence roygbv
        jump = (distances[instruction] - distances[position]) % 6
        # conditional that makes sure that same letter jumps are correct
        if jump == 0:
            jump = 6
        # accumulates jump values into total distance
        distance += jump
        # new position
        position = instruction
        
    return distance
    
# initializingf counts for each letter
counts = {'r': 0, 'o': 0, 'y': 0, 'g': 0, 'b': 0, 'v': 0}

# counts each letter, updating counts dict
for letter in program:
    counts[letter] += 1
    
# generates new program:
# the farthest jump from r is r until there are no more r's.
# The next best option is v. And so on.
newprogram = ('r' * counts['r']) + ('v' * counts['v']) \
             + ('b' * counts['b']) + ('g' * counts['g']) \
             + ('y' * counts['y']) + ('o' * counts['o'])

print(f'Part 1: \n{calcdistance(program)}\n')
print(f'Part 2: \n{calcdistance(newprogram)}')


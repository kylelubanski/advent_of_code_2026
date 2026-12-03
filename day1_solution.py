'''
KYLE LUBANSKI
Advent of Code 2026
Day 1
'''

# convert input into list
with open('day1input.txt') as file:
    nums = []
    for line in file:
        nums.append(int(line))

# counts appearance of each number in list
counts = {}
for n in nums:
    counts[n] = counts.get(n, 0) + 1

def solve(list):
    '''
    args: list of three numbers
    rets: solution
    does: multiplies the three numbers together
    '''
    solution = 1
    for i in range(0,3):
        solution *= list[i]
    return solution

#####

top3 = sorted(counts, key=counts.get, reverse=True)[0:3]
bottom3 = sorted(counts, key=counts.get, reverse=False)[0:3]
    
print(solve(top3))
print(solve(bottom3))
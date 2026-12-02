from pathlib import Path
from typing import Counter, List

# https://adventofcode.com/2026/day/1

filename = Path(__file__).parent / "input.txt"



with open(filename) as file:
    input = [int(line.rstrip()) for line in file]


'''

------------------------------------ SOLUTION 1 ------------------------------------------------------------------------
same code as before, but add a reverse flag to the sorting
'''


def day1_p2_solution(input: List[int], n: int = 3, looking_for_most: bool = False):
    counter = Counter(input) # same as looping over in a dictionary and counting all occurances

    most_frequent_IDs = sorted(counter.keys(), key=lambda x: counter[x],reverse=looking_for_most)


    ans = 1
    for i in range(n):
        id = most_frequent_IDs[i]
        ans *= id

    return ans

    
    
    
sample_input = [57, 57, 55, 57, 76, 78, 57, 45, 43, 78, 43, 76, 43, 78, 57, 45, 57, 76, 43, 43, 76]
sample_output = 193050
if day1_p2_solution(sample_input) == sample_output:
    print("sample test passed")



print(f"{day1_p2_solution(input)=}")
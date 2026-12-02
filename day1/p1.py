from pathlib import Path
from typing import Counter, List

# https://adventofcode.com/2026/day/1

# used so we can run this file anywhere and "relativly" import the input file (its saying that we take THIS file
# get its .parent, then we go down one more level (to the same level of THIS file and grab `input.txt` since 
# its its sibling (they share the same parent folder)))
filename = Path(__file__).parent / "input.txt"

# print(f"{type(filename), {filename}}")

with open(filename) as file:
    input = [int(line.rstrip()) for line in file]

# print(input)
# print(len(input))

# print(f"{max(input)=}, {min(input)=}")
'''

------------------------------------ SOLUTION 1 ------------------------------------------------------------------------
to minimize space we could in theory make an array of length 999 and use that as a counting array, but would not scale
to any arbitrary input size, we could instead make the array the length of the range of numbers, but if the numbers are
spares (the numbers are far apart), then it would introduce a lot of wasted memory because wed make an array of say 10k 
legnth for say 10 numbers [1,2,3,4,5,6,7,8,9,10_000] -> len(counting_array) == 99_999

------------------------------------ SOLUTION 2 ------------------------------------------------------------------------
make a counting dictionary, then loop thru and grab the top 3, in top_3[] and return the top_3[0] * top_3[1] * top_3[2]

trade off: doesnt scale to arbitary N of items we are searching for (would have to extend the top_3 array to top_N and 
change the code)

------------------------------------ SOLUTION 3 ------------------------------------------------------------------------
make a counting dictionary, then sort the keys in the dictionary (the unique values seen in the list) by occurance,

then loop over N (n is an input in the function and for the sake of the problem defaults 
(and will always be for this problem) to 3), then multiply in an `ans` variable the first N of the sorted occurance array
'''


def day1_p1_solution(input: List[int], n: int = 3):
    counter = Counter(input) # same as looping over in a dictionary and counting all occurances

    most_frequent_IDs = sorted(counter.keys(), key=lambda x: counter[x],reverse=True)

    # me realizing this was lowkey useless bc Counter class alr sorts its values internally by occurance count
    # update: maybe untrue idk

    # print(list(counter.keys()) == most_frequent_IDs)
    # print(f"{list(counter.keys())=}")
    # print(f"{most_frequent_IDs=}")

    ans = 1
    for i in range(n):
        id = most_frequent_IDs[i]
        # print(f"{id=}, {counter[id]=}")
        ans *= id

    return ans

    
    
    
sample_input = [57, 57, 55, 57, 76, 78, 57, 45, 43, 78, 43, 76, 43, 78, 57, 45, 57, 76, 43, 43, 76]
sample_output = 186276
if day1_p1_solution(sample_input) == sample_output:
    print("sample test passed")

# ok this code passed, but im lowkey lost, bc looking at the output, we have multiple KEYS (gift IDs) that have the
# same occurance count? so idk how the output worked, unless it assumes that any permutation of any IDs that match the top 3
# occurance count works, but id imagine theres only one solution

# LMAO NVM the top 3 are unique, everything else isnt haha
print(f"{day1_p1_solution(input)=}")
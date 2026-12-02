from pathlib import Path


mapping = {
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
    "r": 6,
}

input1, output1 = "roygbv", 11
input2, output2 = "vbgyor", 30
input3, output3 = "vvvvvv", 35

filename = Path(__file__).parent / "input.txt"
with open(filename) as file:
    full_input = file.read()

'''   
             -    _
        roygbvroygbv
        612345612345
------------------------------------------------------------------------------------
        prev = 6
        next = 1

        distance = 1

        (6-6) + 1 = 1 = distance
------------------------------------------------------------------------------------

        prev = 5
        next = 4

        distance = 5

        (6-5) + 4 = 5
        '''
def day2_p1(input):
    total = 0
    prev = mapping["r"]
    for char in input:
        next = mapping[char]

        if prev < next:
            total += next - prev
    
        else:
            total += (6-prev) + next

        prev = next

    
    return total




assert day2_p1(input1) == output1
assert day2_p1(input2) == output2
assert day2_p1(input3) == output3

print(f'{day2_p1(full_input)=}')


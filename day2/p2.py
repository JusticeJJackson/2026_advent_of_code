

from pathlib import Path
from typing import Counter


input1, output1 = "vrvbvg", 33
input2, output2 = "groovyyoyo", 55
input3, output3 = "roygbvroygbvroygbv", 103

filename = Path(__file__).parent / "input.txt"
with open(filename) as file:
    full_input = file.read()


distance_from_origin = {
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
    "r": 6,
}

def day2_p2(input):

    counter = Counter(input)

    unique_colors = sorted(list(set(input)), key=lambda x: distance_from_origin[x], reverse=True)
    total = 0

    prev = distance_from_origin["r"]
    for color in unique_colors:
        next = distance_from_origin[color]
        if prev < next:
            total += next - prev
            
        else:
            total += (6-prev) + next
        
        if counter[color] > 1:
            total += (counter[color] - 1) * 6

        prev = next

    return total




    

assert day2_p2(input1) == output1
assert day2_p2(input2) == output2
assert day2_p2(input3) == output3

print(f'{day2_p2(full_input)= }')
# Day 1: https://adventofcode.com/2026/day/1


ids = []
with open("inputs/day_1.txt", "r", encoding="utf-8") as file:
    for line in file:
        ids.append(int(line))
        

# we append everything to our ids list.
# we need the top 3 most freqeuent ids

# Option 1 --> Couldve done this via a sql query if i threw all the values into a db
# Option 2 (whatim doing) --> Just create a dict that tracks frequency of ids, and grab the top 3.

freq = {}


for value in ids:
    if value in freq:
        freq[value] += 1 # increment the counter every time we encounter the value
    else:
        freq[value] = 1 # otherwise this value is new to our dict, so increment counter by 1
        
# now that we've created our frequency tracker,

top_3 = [(0,0), (0,0), (0,0)]

for value in freq:
    
    count = freq[value]
    least_freq_tuple = min(top_3) # if i have [(2, 14), (8, 4), (57, 23)], then (2,14) is the min, which we wull replace the tuple with a more frequent one
    
    if count > least_freq_tuple[0]:
        idx = top_3.index(least_freq_tuple) # grab da index of smallest tuple, we need it for replacemnt with a more freq tuple
        top_3[idx] = (count, value)
        
        
print(top_3[0][1] * top_3[1][1] * top_3[2][1])


bottom_3 = [(float("inf"), 0), (float("inf"), 0), (float("inf"), 0)]
    
for value in freq:
    
    count = freq[value]
    most_freq_tuple = max(bottom_3) # if i have [(2, 14), (8, 4), (57, 23)], then (57, 23) is the min, which we wull replace the tuple with a more frequent one
    
    if count < most_freq_tuple[0]:
        idx = bottom_3.index(most_freq_tuple) # grab da index of largest tuple, we need it for replacemnt with a less freq tuple
        bottom_3[idx] = (count, value)   
        

print(bottom_3[0][1] * bottom_3[1][1] * bottom_3[2][1])


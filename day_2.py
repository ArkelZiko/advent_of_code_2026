with open("inputs/day_2.txt", "r", encoding="utf-8") as file:
    path = file.readline()
    
    
print(path)

# pattern is roygbvroygbvroygbvroygbv......
# so it just reperats over and over
# we need to start at r --> Which is red.

# possible colours:
# r -> red
# o -> oragne
# y -> yellow
# g -> green
# b -> blue
# v -> violet

distance_mapping = {
    "r" : {"r" : 6,
           "o" : 1,
           "y" : 2,
           "g" : 3,
           "b" : 4,
           "v" : 5
           },
    "o" : {"o" : 6,
           "y" : 1,
           "g" : 2,
           "b" : 3,
           "v" : 4,
           "r" : 5
            },
    "y" : {"y" : 6,
           "g" : 1,
           "b" : 2,
           "v" : 3,
           "r" : 4,
           "o" : 5
           },
    "g" : {"g" : 6,
           "b" : 1,
           "v" : 2,
           "r" : 3,
           "o" : 4,
           "y" : 5
           },
    "b" : {"b" : 6,
           "v" : 1,
           "r" : 2,
           "o" : 3,
           "y" : 4,
           "g" : 5
           },
    "v" : {"v" : 6,
           "r" : 1,
           "o" : 2,
           "y" : 3,
           "g" : 4,
           "b" : 5
           },
}

total_distance = 0
start_colour = "r"

for colour in path:
    total_distance += distance_mapping[start_colour][colour]
    start_colour = colour
    
print(total_distance)


print(len(path))

colour_tracker = {}

for colour in path:
    if colour in colour_tracker:
        colour_tracker[colour] += 1
    else:
        colour_tracker[colour] = 1
        
print(colour_tracker)

# lingest distance would be rrrrr... vvvvv .... b...., g ..... etc

total_distance = (
    (colour_tracker["r"] * 6) # we start on red so every red is 6 away
    + ((colour_tracker["v"] * 6) - 1) # first jump from red to violet is 5 tiles, the rest are 6
    + ((colour_tracker["g"] * 6) - 2)  # no blue, so v -> g is only 4 colour away at the start
    + ((colour_tracker["y"] * 6) - 1)
    + ((colour_tracker["o"] * 6) - 1)
)

print(total_distance)
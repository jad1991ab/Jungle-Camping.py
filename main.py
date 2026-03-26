"""evaluate each noise to determine which animal it belongs to. Lions say 'Grr', Tigers say 'Rawr', Snakes say 'Ssss', and Birds say 'Chirp'.

Input Format: 
A string that represent the noises that you hear with a space between them."""

#input
noises = input().split()
animals =[]

for noise in noises:
    if noise == 'Grr':
        animals.append('Lion') # Added quotes and fixed indentation
    elif noise == 'Rawr':
        animals.append('Tiger')
    elif noise == 'Ssss':
        animals.append('Snake')
    elif noise == 'Chirp':
        animals.append('Bird')
    

"""Output Format: 
A string that includes each animal that you hear with a space after each one. (animals can repeat)"""

#output
# Use .join() to create a string with spaces between names
print(" ".join(animals))


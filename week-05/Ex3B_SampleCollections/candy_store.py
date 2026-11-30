candies = ('skittles', 'gummy bears', 'jolly ranchers')
flavors = ('green apple', 'mango', 'cherry')

combinations = set()

combinations.add(f'{candies[0]} {flavors[1]}')
combinations.add(f'{candies[1]} {flavors[2]}')
combinations.add(f'{candies[2]} {flavors[0]}')

print("Today's candy options include:", combinations)

# When printing the output multiple times, the order of the set changes each time.


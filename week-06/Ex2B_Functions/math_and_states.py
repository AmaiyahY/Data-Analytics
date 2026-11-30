# Imporint functions

import random
import math
import statistics

vals_1_100 = range(1,100)
vals_sample = random.sample(vals_1_100, 75)
vals_choices = random.choices(vals_1_100, k = 200)
radius = random.randint(3,10)
pi = math.pi

#Experementing with a subset of integer 1-100(sample)
sum_of_sample = sum(vals_sample)
mean_of_sample = statistics.mean(vals_sample)
median_of_sample = statistics.median(vals_sample)

#Expermenting with a superset of 200 values, integers 1-100(choices)
mean_of_choices = statistics.mean(vals_choices)
median_of_choices = statistics.median(vals_choices)
mode_of_choices = statistics.mode(vals_choices)
stdev_choices = statistics.stdev(vals_choices)
Variance_choices = statistics.variance(vals_choices)

#Modeling a random circle, rounding up and rounding down
area = pi * radius ** 2
area_up = math.ceil(area)
area_down = math.floor(area)

#Displaying output, remember to use \n' for line breaks
#Subset sample 1-100
print(f'Experimenting with a subset of intergers 1-100:')
print(f'Sum of 75 sample values from 1 to 100: {sum_of_sample}')
print(f'Average of 75 sample values: {mean_of_sample:.2f}')
print(f'Median of 75 sample values: {median_of_sample}')
print(f'\n')

#superset of 200 values (choices)
print(f'Experimenting with a superset of 200 values, intergers 1-100:')
print(f'Average of 200 values: {mean_of_choices:.2f}')
print(f'Median of 200 values: {median_of_choices:.2f}')
print(f'Mode of 200 values: {mode_of_choices}')
print(f'Standard Deviation of 200 values: {stdev_choices:.2f}')
print(f'Variance of 200 values: {Variance_choices:.2f}')
print('\n')

#Modeling randon circles
print(f'Modeling a random circle:')
print(f'Radius = {radius}, area = {area_up} (rounded up to the nearest integer)')
print(f'Radius = {radius}, area = {area_down} (rounded down to the nearest integer)')
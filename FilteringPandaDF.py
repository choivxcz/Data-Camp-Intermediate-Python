
import pandas as pd
#Task 1
# Import cars data
cars = pd.read_csv('cars.csv', index_col = 0)

# Extract drives_right column as Series: dr
dr = cars['drives_right']

# Use dr to subset cars: sel
sel = cars['drives_right']

# Print sel
print (sel)

#task2

# Convert code to a one-liner
sel = cars[cars['drives_right']]

# Print sel
print(sel)# Convert code to a one-liner
sel = cars[cars['drives_right']]

# Print sel
print(sel)

#task3
cpc = cars['cars_per_cap']
# Create car_maniac: observations that have a cars_per_cap over 500
car_maniac = cars[cpc > 500]


# Print car_maniac
print(car_maniac)

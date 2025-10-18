# A program that calculate the sewing fee for my mom 
str_length = input ("Enter the length of the fabric in meters: \n")
str_price_per_meter = input ("Enter the price per meter: \n")
str_other_fee = input ("Enter any other fees: \n")
# Convert the string inputs to float
float_length = float (str_length)
float_price_per_meter = float (str_price_per_meter)
float_other_fee = float (str_other_fee)
# Calculate the total fee of items
total_fee_of_items = float_length * float_price_per_meter + float_other_fee
# Calculate the worker fee 
worker_fee = total_fee_of_items * 0.5
print ("The worker fee is: " + str (worker_fee))
# Calculate the total sewing fee
all_fee = total_fee_of_items + worker_fee
print ("The total sewing fee is: " + str (all_fee))
# this (//) gives the integer value of a division
# this (%) gives the remainder of a division 
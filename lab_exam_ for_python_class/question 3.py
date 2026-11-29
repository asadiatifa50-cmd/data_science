numbers = [12, 7, -4, 12, 18, 5, -3, 8, 18] 

non_negative=[]
unique_non_negative=[]
count=0
sumeven=0

for number in numbers:
    if number>=0:
        non_negative.append(number)
        if number%2==0:
            sumeven+=number
    else:
        count+=1

for number in non_negative:
    if number not in unique_non_negative:
        unique_non_negative.append(number)

print (numbers[1:8:2])
print(non_negative)
print(unique_non_negative)
print(sumeven)
print(f"There is {count} negative number in the numbers")
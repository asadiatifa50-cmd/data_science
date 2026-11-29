n= int(input("Enter a Number:"))
sum=0
count_odd=0
sum_three=0
total=0

if n<=0:
    print("Invalid Number")

else:
    for i in range(1, n+1):
        total+=i
        
        if i%2==0:
            sum+=i

        else:
            count_odd+=1

        if i%3== 0 and i%5==0:
            sum_three+=i

average= total/n 

print(f"Sum of even number: {sum}")
print(f"Number of odd number: {count_odd}")
print(f"Sum of numbers divisible by both 3 and 5: {sum_three}")
print(f"Average={average}")

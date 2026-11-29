
mark= int(input("Enter your mark: "))

if mark >100 or mark<0:
    print("Invalid Mark!")

else:
    if mark>=80:
        print("Grade: A")
        print("Result: pass")

    elif mark>=70:
         print("Grade: B")
         print("Result: pass")
    elif mark>=60:
        print("Grade: C")
        print("Result: pass")
    elif mark>=50:
        print("Grade: D")
        print("Result: pass")
    else:
        print("Grade: F")
        print("Result: Fail")



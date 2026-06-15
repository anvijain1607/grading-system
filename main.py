#wap to show students grades by entring 5 subject marks then calculating average marks and grades if the average is between 91 to 100 grade is A1,if average is between 81 to 90 grade is A2,and so on do it till grade E2 other than that fail.
 
english=int(input("Enter your english marks"))
Maths=int(input("Enter your maths marks"))
Science=int(input("Enter your science marks"))
History=int(input("Enter your history marks"))
Art=int(input("Enter your art marks"))
avg=(english+Maths+Science+History+Art)//5
if avg in range(91,101):
    print("Your grade is A1")
elif avg in range(81,91):
    print("Your grade is A2")
elif avg in range(71,81):
    print("Your grade is B1")
elif avg in range(61,71):
    print("Your grade is B2")
elif avg in range(51,61):
    print("Your grade is C1")
elif avg in range (41,51):
    print("Your grade is C2 ")
elif avg in range(31,41):
    print("Your grade is D1")
elif avg in range(21,31):
    print("Your grade is D2")
elif avg in range(11,21):
    print("Your grade is E1")
elif avg in range(0,11):
    print("Your grade is E2")
else:
    print("Invalid marks")
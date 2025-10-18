a = input("Enter your name:- ")
e = int(input("In which class do you study:- "))
i = int(input("Enter your Roll number:- ")) 

s1 = input("\nEnter 1st subject name:- ")
m1 = int(input(f"Enter marks in {s1}:-"))

s2 = input("\nEnter 2nd subject name:- ")
m2 = int(input(f"Enter marks in {s2} :-"))

s3 = input("\nEnter 3rd subject name:- ")
m3 = int(input(f"Enter marks in {s3} :-"))

s4 = input("\nEnter 4th subject name:- ")
m4 = int(input(f"Enter marks in {s4} :-"))

s5 = input("\nEnter 5th subject name:- ")
m5 = int(input(f"Enter marks in {s5} :-"))

print("\n Summary =",{s1 : m1,s2 : m2, s3 : m3,s4 : m4, s5 : m5})

print("\n----Student details----")
total = m1+m2+m3+m4+m5
print("\n Total =",total)

avg = total/500*100
print("\n Average =",avg)

if avg <= 32:
	print("\n Sorry",a,"you are faild in exams.")
elif avg >32 and avg <= 45:
	print("\n Congratulations!",a,", You are passed by 3rd division.")
elif avg > 45 and avg <= 60:
	print("\n Congratulations!",a,", You are passed by 2nd division.")
else:
	print("\n Congratulations!",a,", You are passed by 1st division.")
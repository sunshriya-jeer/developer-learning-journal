name= input("Enter your name: ")
college= input("Enter your college name")
subject1=int(input("enter english marks:"))
subject2=int(input("enter hindi marks:"))
subject3=int(input("enter marathi marks:"))
total=subject1+subject2+subject3
percentage=total/300*100
if percentage>=90:
   grade = "A"
elif(percentage>=75):
   grade = "B"
elif(percentage>=60):
   grade = "C"
elif(percentage>=40):
   grade = "D"
else:
   grade = "Fail"
print("Your grade is:", grade)
print("=====================")
print("   STUDENT RESULT")
print("=====================")
print("student name:",name)
print("College:",college)
print("Subjects marks:")
print("English:",subject1)
print("Hindi:",subject2)
print("Marathi:",subject3)
print("Total marks:",total)
print("percentage:",round(percentage,2),"%")
print("Grade:",grade)
with open("student_result.txt","a") as file:
   file.write("Student name:"+ name + "\n")
   file.write("college :"+ college + "\n")
   file.write("English:"+ str(subject1) + "\n")
   file.write("Hindi:"+ str(subject2) + "\n")
   file.write("Marathi:"+ str(subject3) + "\n")
   file.write("Total marks:"+ str(total) + "\n")
   file.write("Percentage:"+ str(round(percentage,2)) + "\n")
   file.write("Grade:"+ grade + "\n")
   
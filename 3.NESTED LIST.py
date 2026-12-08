
 #step1:Read the number of students
n=int(input("Enter the number of students:"))
 #step2:create an empty nested list
student=[]
 #step3:accept student details
for i in range(n):
    print(f"\n Enter details for student{i+1}")
    name=input("Enter student name:")
    mark1=float(input("Enter marks in subject 1:"))
    mark2=float(input("Enter marks in subject 2:"))
 #create an inner list for each student
student_record=[name,mark1,mark2]
 #Add the inner list to the outer list
student.append (student_record)
 #step4:Display the complete nested list
print("\n---COMPLRTE NESTED LIST---")
print(students)
 #step5:Access individual elements
print("\n---ACCESSING NESTED LIST ELEMENTS---")
if len(students)>0:
   print("first students name:",students[0][0])
   print("first students subject1 marks:",students[0][1])
   print("first students subject2 marks:",students[0][2])
 #step6:Display all student details
print("\n---STUDENT MARKS REPORT---")
for student in students:
    name=student[0]
    mark1=student[1]
    mark2=student[2]
    total=mark1+mark2
    average=total/2
    print("\n student name:",name)
    print(" subject1 marks:",mark1)
    print(" subject2 marks:",mark2)
    print(" total marks:",total)
    print("average marks:",average)
print("\n program completed successfully")

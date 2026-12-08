name=input("Enter student name:")
mark1=float(input("Enter marks in subject 1:"))
mark2=float(input("Enter marks in subject 2:"))
mark3=float(input("Enter marks in subject 3:"))
student=(name,mark1,mark2,mark3)
print("\n---TUPLE PACKING---")
print("packed student Tuple:",student)
name,subject1,subject2,subject3 = student
print("\n---TUPLE UNPACKING---")
print("student name:",name)
print("subject 1 marks:",subject1)
print("subject 2 marks:",subject2)
print("subject 3 marks:",subject3 )
total=subject1+subject2+subject3
average=total/3
print("\n---STUDENT MARKS REPORT---")
print("total marks:",total)
print("average marks:",round(average,2))
print("\n program completed successfully.")      
       
       

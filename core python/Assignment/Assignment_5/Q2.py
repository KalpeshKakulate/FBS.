# Enter number of students from user. For those many students accept marks of 5 subject marks from user 
# and calculate percentage. Display all percentage and average percentage of students.

n = int (input("Enter the number of student:"))
total_percentage = 0
for i in range (1,n+1):
    total_marks=0
    print("Enter the marks of student:",i)
    for j in range(1,6):
        marks=int(input(f"Enter the subject {j} marks:"))
        total_marks=total_marks+marks
    percentage=total_marks/5
    print("Student",i,"persentage:",percentage,"%")
    total_percentage=total_percentage+percentage
average = total_percentage / n
print("Average persentage:",average,"%")    
student_name=input("Enter the student's name:")

score1=float(input("Enter score1:"))
score2=float(input("Enter score2:"))
score3=float(input("Enter score3:"))
score4=float(input("Enter score4:"))
score5=float(input("Enter score5:"))

sum=score1 + score2 + score3 + score4 + score5 
average=sum/5

print("==== STUDENT REPORT ====")
print("STUDENT NAME:", student_name)
print("total score:",sum)
print("AVERAGE SCORE:",round(average,2))
n = int(input("Enter number of students : "))
student = {}

for i in range(n):
    name = input("Enter student name : ")
    marks = list(map(int, input("Enter marks : ").split()))
    student[name] = marks

avg = {}
for name, marks in student.items():
    avg_marks = sum(marks)/len(marks)
    avg[name] = avg_marks

print("\nAverage marks of all students : ")
for name, average in avg.items():
    print(f"{name} : {average}")
    
top_scorer = max(avg, key=avg.get)
print(f"\nTop scorer = {top_scorer} with the average of {avg[top_scorer]}")
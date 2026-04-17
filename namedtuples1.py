from collections import namedtuple
sum=0
student = namedtuple('student', ['name','id','marks','Class'])
number_of_students = int(input())
column_names = input().split()
students = []
for i in range(0,number_of_students):
    raw_data = input().split()
    data = {}
    for j in range(len(column_names)):
       data[column_names[j]]= raw_data[j]
    students.append(data)

    stud = student(name = students[i]["name"],id = students[i]["id"],marks = int(students[i]["marks"]),Class = students[i]["class"])

    sum += stud.marks
average = sum / number_of_students
print(average)


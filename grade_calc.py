student_details = {
    "list1" : ["mugil","ssga"],
    "list2" : ["navil","ssga"],
    "list3" : ["latha","unom"],
    "list4" : ["obuli","psg"]
}

student_marks = {
    "mugil" : (78,89,45,78,67),
    "navil" : (67,89,98,56,47),
    "latha" : (85,69,79,59,49),
    "obuli" : (67,78,79,77,90)
}

student_grade = {
    "A+" : {"lb":9,"ub":10},
    "A" :{"lb":8,"ub":8.9} ,
    "B+" : {"lb":7,"ub":7.9},
    "B" : {"lb":6,"ub":6.9},
    "C+":{"lb":5,"ub":5.9},
    "C" : {"lb":4,"ub":4.9},
    "D+" : {"lb":3,"ub":3.9},
    "D" : {"lb":2,"ub":2.9},
    "F" : {"lb":1,"ub":1.9}
   }

def avg_calc (*marks) :
    sum = 0
    for args in marks:
        sum += args
    percent = sum%100
    avg = percent/10
    return avg

#print(avg_calc(*student_marks["latha"]))

result = avg_calc(*student_marks["mugil"]) 
#print(result)

for grade,value in student_grade.items():
   
    if  value["lb"]<=result<=value["ub"]:
        #print(grade)
        break

print("NAME = ",student_details["list1"][0])
print("SCHOOL = ",student_details["list1"][1])
print("average =",result )
print("grade=", grade)

print(f"name={student_details["list2"][0]} \n school= {student_details["list2"][1]} \n average= {result}\n grade={grade}")
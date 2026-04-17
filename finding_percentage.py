n = int(input())
student_marks = {}
for _ in range(n):
    name, *line = input().split()[:4]
    scores = list(map(float, line))
    student_marks[name] = scores

def avg_clc(input_name): 
    total = 0
    for name,score in student_marks.items():
        if name == input_name:
            for marks in score:
                total += marks
    avg = total/3   
    return avg
query_name = input()
result = avg_clc(query_name)
print(f"{result:.2f}")

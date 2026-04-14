records = [
    ("Ali", "Math", 85),
    ("Sara", "Math", 90),
    ("Ali", "Science", 78),
    ("Sara", "Science", 88),
    ("Ali", "English", 92),
    ("Sara", "English", 85)
]


dict={}

for i in range(len(records)):
    name = records[i][0]
    sub = records[i][1]
    grade = records[i][2]
    
    if name not in dict:
        dict[name]={}
    
    dict[name][sub]=grade

print(dict)

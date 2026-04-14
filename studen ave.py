dict1= {
    'Ali': {'Math': 85, 'Science': 78, 'English': 92},
    'Sara': {'Math': 90, 'Science': 88, 'English': 85}
    }

total=0
for item in dict1['Ali'].items():
    aliGrade= item[1]
    #total=0
    for i in range(3):
        total+=item[1]
print(total)
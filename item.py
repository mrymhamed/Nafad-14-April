contacts = { "Maryam": [912345,612345],
             "Sarah" : 812345,
             "Maya" : 712345
             }

for item in contacts.items():
    print(item[0],item[1])
    
#to print list alone
"""  if type(item[1]) is list:
        for i in item[1]:
            print(i)"""
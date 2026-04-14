contacts = { "Maryam": [912345,612345],
             "Sarah" : 812345,
             "Maya" : [712345,51234]
             }


for key in contacts:# to print key
    if type(contacts[key]) is list: # to check if it is list
        for i in range(len(contacts[key])):#if it list loop through it 
            print(key,contacts[key][i])#to print key and each list alone i will go through each elemnt and it will print it
      
    else:
        print(key,contacts[key])
        
    
        
"""# Remove method
data = [1,2,3,4,5,6,7,8,9]
del data[2] ## del is used delete data 
print("remove", data)
"""
## remove data
## data.remove()
## pop is used to delete last data

## data.pop()
## data.pop(0)
## print("removed",data)

## data = [1,2,3,4[5,6,7[8,8,0]]]
## a = data[-1][-1][0]
## b= a[-1]
## print(a)

## dictionaries (dict)
"""
data = {
    "name":"kkj",  ## where name is key and kkj is value 
    "add" : "jnk"
}
print(data["name"])
print(data.keys())  # .keys is used to find the keys from dict
print(data.values()) # .values is used to find the key's valuse from dict

## method of adding data into dict indiviually
data['phone'] = 9807639023
print(data)"""

"""data.update({"call":6966,"class":"eight"}) # used to add multiple data to the dict
print(data)"""

## methods of removing
## del data["key's name"]
## data.popitem()
## print(data.get('as','not found')) is used to set error message if found ta then disply 
"""

student = {
    "id": 101,
    "name": "Sudan",
    "age": 22,
    "course": "Python",
    "marks": [78, 85, 90],
    "is_active": True,
    "num":{
        "ntc":980,
        "ncell":{
            "telecom":"nepal"
        }
    }
}

print(f'{student[name]}'s total mark is {student[marks][0]+student[marks[1]]+student[marks[2]]}best)"""

# A basic dictionary
student = {
    "name": "Alice",
    "age": 21,
    "course": "Computer Science",
    "mark": [45, 46],
    "gpa": 3.8,
    "address": "janakpur",
    "phone":{
        "ntc":9807639023,
        "ncell" : 9705739023
    }
}

print(student["gpa"])
total = sum(student["mark"])
print(total)
print(f'your name is{student["name"]} and your are from {student["address"]} you obtain{total}')
print({student["phone"]["ntc"]})
print(student.get("name", "not found"))
print(student.keys())


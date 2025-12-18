## lst make list ask a input from the user find the user number
lst = ["ram", 5, "hari", 14.5, 6, "mohan"]
ind = int(input("enter a index: "))
## print(len(lst[-1]))
## print(lst[0:5])
ind2 = len(lst)
if ind < ind2 and ind >= -ind2:
    print(f'the valid value of {ind} is {lst[ind]}')
else:
    print(f'not valid')
# add method 
# 1. Append: add data to the last
# 2. insert: 
# 3. extends:
# 4. concat:

## fruits = ["apple", "mango", "orange", "banana", "grapes", "gauva"]
## ask = int(input("enter a index value"))
## length = len(fruits)
## print(length)
## print(fruits[1:4])
## print(fruits[-1:-4])
## print(fruits[-2])
## print("value at index", ask, "is", fruits[ask])

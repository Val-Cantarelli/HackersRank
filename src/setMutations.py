# Not good

_ = int(input())
setA = set(map(int,input().split()))
numberSets = int(input())

for i in range(numberSets):
    operation, *element = input().split()
    setB = set(map(int,input().split()))
    
    if operation == "intersection_update":
        setA.intersection_update(setB)
    elif operation == "update":
        setA.update(setB)
    elif operation == "symmetric_difference_update":
        setA.symmetric_difference_update(setB)
    elif operation == "difference_update":
        setA.difference_update(setB)
           
print(sum(setA))
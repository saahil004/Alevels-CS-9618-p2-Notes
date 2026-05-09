arr = [4,21,3,243,1,2]

lb = 0
ub = 5

for i in range(6):
    for j in range(ub):
        if arr[j] > arr[j + 1]:
            temp = arr[j]
            arr[j] = arr[j + 1]
            arr[j + 1] = temp
        #endif
    #next j
    ub = ub - 1
#next i

print(arr)    
            
list1=[1,2,3,2,1,4,5,3,3,11,4,3,2,12,1,2]
list1.sort()
count=0
for i in range(len(list1)) :
    j=i+1
    for j in range(len(list1)):
        if(list1[i]!=list1[j]):
            count=count+1
            print(list1[i])
        else:
            continue



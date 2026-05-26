def ternary(items,target):
    begin,end = 0,len(items)-1
    while begin <= end:
        mid1 = begin + (end - begin) // 3
        mid2 = end - (end - begin) // 3
        if items[mid1] == target: return mid1
        elif items[mid2] == target: return mid2

        #first portions
        elif target < items[mid1]:
            end = mid1 - 1

        #third portion    
        elif target > items[mid2]:
            begin = mid2 + 1

        #second portion
        else:
            begin = mid1 + 1
            end = mid2 - 1
    return -1

print(ternary([1,2,3,4,5,6,7,8,9], 5))
print(ternary(["flask","hibernate","kepler","laravel","maven","ovack"], "laravel"))
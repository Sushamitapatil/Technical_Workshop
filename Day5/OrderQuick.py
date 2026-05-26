def findPivot(items,start,end):
    piData = items[end]
    it = start - 1
    for cur in range(start,end):
        if items[cur]>=piData:
            it+=1
            items[cur],items[it] = items[it],items[cur]
    items[end],items[it+1] = items[it+1],items[end]
    return it+1
def ordering(items,start,end):
    if start < end:
        pi = findPivot(items,start,end)
        ordering(items,start,pi-1)
        ordering(items,pi+1,end)
    return items    

print(ordering([38, 27, 43, 3, 9, 82, 10],0,6))
print(ordering(["flask","hibernate","laravel","kepler","ovack","maven"],0,5))

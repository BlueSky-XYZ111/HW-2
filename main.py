def myfunction(n):
    for i in range(0,n+1):
        print("First Loop")

    j = 1
    while(j<=n+1):
        print("Second Loop", j)
        j = j*2

    for i in range(0,100):
        print("Third Loop")

myfunction(4)

# ANSWERS : 
# the time complexity of each loop is linear i.e O(n)
# the total time complexity is also linear (since there are no nested loops) .
# Hence the total time complexity is O(n) i.e. linear time complexity. 
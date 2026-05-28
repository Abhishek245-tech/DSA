# *
# * *
# * * *
# * *
# *
def pattern(n):
    for i in range(0,n):
        for j in range(0,n):
            if(i<=n//2):
                if(j<=i):
                    print("*", end=" ")
                else:
                    print(" ", end=" ")
            else:
                if(j+i<n):
                    print("*", end=" ")
                else:
                    print(" ", end=" ")
        print()
              

n = 8
pattern(n)
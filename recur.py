# recursion in python 

def show(n):
    # base case decide where to stop the program
    if(n ==0):
        return
    print(n)
    show(n-1)


show(5)  


# finding factorial in python using recursion

def fact(num):
    if(num == 0 or num == 1):
        return 1
    return fact(num-1) * num


print(fact(5))

# calculating sum using recursion

def sum(nu):
    if(nu ==0):
        return 0
    return sum(nu-1)+nu
print(sum(5))
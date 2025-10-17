try:
    num=int(input("input a number: "))
    num1=int(input("input a number: "))
    Res=num/num1
    res=num+num1
    print("Result is:",Res)
    print("2nd Result is:",res)

except ValueError:
    print("Exception", ValueError)
except ZeroDivisionError:
    print("Exception", ZeroDivisionError)
except NameError:
    print("Exception", NameError)

finally:
    print("I am always here")
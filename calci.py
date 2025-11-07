def addition(v1,v2):
    return v1+v2
def substract(v1,v2):
    return v1-v2
def multiplication(v1,v2):
    return v1*v2
def division(v1,v2):
    return v1/v2
def average(v1,v2):
    return (v1+v2)/2
print("select option 1,2,3,4,5=")
select=int(input("enter the num="))
num1=int(input("enter num1="))
num2=int(input("enter num2="))
if select==1:
    print(num1,"+",num2,"=",addition(num1,num2))
if select==2:
    print(num1,"-",num2,"=",substract(num1,num2))
if select==3:
    print(num1,"*",num2,"=",multiplication(num1,num2))
if select==4:
    print(num1,"/",num2,"=",division(num1,num2))
if select==5:
    print(num1,"%",num2,"=",average(num1,num2))
                    

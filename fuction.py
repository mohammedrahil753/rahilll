# def farrrenheat_celcious(farrenheat):
#     return(farrenheat-32)*5/9
# print(farrrenheat_celcious(77))
# print(farrrenheat_celcious(95))
# print(farrrenheat_celcious(50))
# def a():
#     print('rahil')
# a()
# def a():
#     return("rahil")
# print(a())
# def my_function(name):
#     print("hello",name)
# my_function('emil')
# def my_function(name):
#     return("hello"+" "+name)
# print(my_function("emil"))
# def name(fname,lname):
#     print(fname+" "+lname)
# name("MOHAMMED","RAHIL")
# def name(fname,lname):
#     return(fname+lname)
# print(name('MOHAMMED ',"RAHIL"))
# def my_fuction(animal,name):
#     print("i have a",animal)
#     print('my',animal+"'s name is",name)
# my_fuction(animal="cat",name="tom ")  
# def my_fuction(person):
#     print("Name:",person["name"])
#     print("Age:",person['age'])
# my_person={"name":'emil',"age":25}
# my_fuction(my_person)
# def my_function(fruits):
#     for fruits in fruits:
#         print(fruits)
# my_fruits=["apple","cherry","banana"]
# my_function(my_fruits)
# def my_function(x,y):
#     return(x+y)
# result=my_function(5,3)
# print(result)
# def my_function(x):
#     if x%2==0:
#         return("even")
#     else:
#         return('odd')
# result=int(input("enter the number"))
# print(my_function(result))
# def my_function(x):
#     return(x*x)
# z=int(input("enetr the number"))
# print(my_function(z))
# def my_function(*numbers):
#     total=0
#     for num in numbers:
#         total+=num
#     return total
# print('total:',my_function(1,2,3))
# print('total:',my_function(10,20,30,40))
# print('total:',my_function(1))
# def my_funtion(*numbers):
#     if len(numbers)==0:
#         return(None)
#     max_num=numbers[0]
#     for num in numbers:
#         if num>max_num:
#             max_num=num
#     return max_num
# print(my_funtion(2,3,4,2,5,2,8,5))
# def my_function(**kid):
#     print("his last name is "+kid["lname"])
# my_function(fname="mohammed",lname="rahil")
# def factorial(n):
#     if n==1:
#         return 1
#     else:
#         return(n* factorial(n-1))
# print (factorial(5))
# try:
#     a= int(input("enter the number"))
#     b=int(input("enter the number"))
#     print(a/b)
# except:
#     print("an error occurd")
# finally:
#     print("execution completed")
# try:
#     a= int(input("enter the number"))
#     b=int(input("enter the number"))
#     result=a/b
# except ZeroDivisionError:
#     print("error:" ,"division by zero not allowed")
# except ValueError:
#     print("error: invalid input p;s enter numeric values")
# else:
#     print("result:",result)
# finally:
#     print('exectionn is completed')
try:
    numbers=[12,35,7,7]
    index=int(input("enter the nuimber"))
    print(numbers[index])
except ValueError:
    print("error: pls enter the intiger value")
except IndexError:
    print("error: enter out of index")
except KeyboardInterrupt:
    print("/ erorr:program intreppted by user")
except Exception as e:
    print("unexpected error",e)
finally:
    print("execution completed")
    
import pyfiglet
def showMenu():
    print("1) add task :   ")
    print("2) show tasks : ")
    print("3) delete tasks : ")
    print("4) Exit")
task = []
print(pyfiglet.figlet_format("Kafroo"))
showMenu()
while True:
 choise =input("please enter your choise : ")

 if choise == "1":
    val = input("please enter your Task : ")
   
    task.append(val)
 elif choise == "2":
    for i in task :
       print(i)
 elif choise == "3":
    rem = (input("please enter the task you want to delete : "))
    index = int(rem)
    del task[index - 1]
 elif choise == "4":
    print ("good bye ")
    break
 else :
    print ("invalid choise ")

    break
 print(50*"*") 
 showMenu()
 print(50*"*")
       
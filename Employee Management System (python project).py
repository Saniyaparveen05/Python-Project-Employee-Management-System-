'''
employee management system
entity:- eid,ename,eadd,esal
operations:-
1.Add new employee
2.View all employee
3.View employee By ID
4.delete an employee
5.update info about an employee
6.Exit
'''
# IMPORTING REQUIRED LIBRARIES
import pickle
import os


# A method to add  a new employee
def addEmployee():
    file=open('employee.bin','ab')
    eid=input("\n\t Enter New Employee ID: ")
    ename=input(f"\t Enter {eid} Name: ")
    eadd=input(f"\t Enter {ename} Address: ")
    esal=input(f"\t Enter {ename} salary: ")
    pickle.dump(eid,file)
    pickle.dump(ename,file)
    pickle.dump(eadd,file)
    pickle.dump(esal,file)
    print("\n\t\temployee added successfully!")
    file.close()
    input("\n\t\tPress Enter To Continue...")

# A method to view all employee details
def viewAllEmp():
    file=open('employee.bin','rb')
    try:
        print("\n\t\t  Employee Details")
        while True:
            print("\temployee ID:",pickle.load(file))
            print("\temployee name:",pickle.load(file))
            print("\temployee address:",pickle.load(file))
            print("\temployee salary:",pickle.load(file))
            print("\t-----------------------------------")
    except:
        pass
    file.close()
    input("\n\t\tPress Enter To Continue...")

# A method to view an Employee detail by ID
def viewEmp():
    file=open('employee.bin','rb')
    try:
        eid=input("\n\t\tEnter Employee ID:")
        while True:
            data=pickle.load(file)
            if data==eid:
                print("\n\t\tEmployee ID:",data)
                print("\t\temployee name:",pickle.load(file))
                print("\t\temployee address:",pickle.load(file))
                print("\t\temployee salary:",pickle.load(file))
                break
    except:
        print("\n\t\tEmployee not found!")
    else:
        print("\n\t\tHere is your employee")
    file.close
    input("\n\t\tPress Enter To Continue...")

# A method to delete an employee
def DeleteEmp():
    file1=open('employee.bin','rb')
    file2=open('temp.bin','ab')
    flag=0
    eid=input("\n\t enter employee ID to delete:")
    try:
        while True:
            data=pickle.load(file1)
            if data==eid:
                pickle.load(file1)
                pickle.load(file1)
                pickle.load(file1)
                flag=1
            else:
                pickle.dump(data,file2)
    except:
        if flag==0:
            print("\n\t employee not found!")
        else:
            print("\n\temployee deleted successfully!")
    file1.close()
    file2.close()
    os.remove('employee.bin')
    os.rename('temp.bin','employee.bin')
    input("\n\t\tPress Enter To Continue...")

# A method to update information about an employee
def updateEmp():
    file1=open('employee.bin','rb')
    file2=open('temp.bin','ab')
    eid=input("\tenter employee ID to update information:")
    flag=0
    try:
        while True:
            data=pickle.load(file1)
            if data==eid:
                pickle.dump(data,file2)
                name=pickle.load(file1)
                pickle.dump(name,file2)
                pickle.load(file1)
                pickle.load(file1)
                print("\t   employee name:",name)
                add=input("\n\tenter new Address:")
                sal=input("\tenter new Salary:")
                pickle.dump(add,file2)
                pickle.dump(sal,file2)
                flag=1
            else:
                pickle.dump(data,file2)
    except:
        if flag==1:
            print("\n\t\temployee updated successfully!")
        else:
            print("\n\t\temployee ID not found!")
    file1.close()
    file2.close()
    os.remove('employee.bin')
    os.rename('temp.bin','employee.bin')
    input("\n\t\tPress Enter To Continue...")

# DASHBOARD
while True:
    print("\n\t\tEMPLOYEE MANAGEMENT SYSTEM")
    print("\n\t\t 1.Add new employee")
    print("\t\t 2.View all employee")
    print("\t\t 3.View employee By ID")
    print("\t\t 4.delete an employee")
    print("\t\t 5.update an employee")
    print("\t\t 0.Exit")
    print("\n\t\tEnter your choice: ",end='')
    ch=int(input())
    if ch==0:
        print("\n\t\tThank you for using our software!")
        break
    elif ch==1:
        addEmployee()
    elif ch==2:
        viewAllEmp()
    elif ch==3:
        viewEmp()
    elif ch==4:
        DeleteEmp()
    elif ch==5:
        updateEmp()
    else:
        input("\n\t\tWrong Entered!\n\t\tTry Again!")


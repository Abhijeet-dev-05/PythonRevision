# f=open('abc.txt','r')
# print(f.name)
# print(f.mode)
# print(f.closed)
# print(f.writable())
# print(f.readable())



# f=open('abc.txt','r')
# data=f.read()
# print(data)


# f=open('abc.txt','w')
# f.write('Durga\n')
# f.write('Solutions')
# f.write('Abhijeet Kumar')


# f=open('abc.txt','w')
# f.write('Hello World\n')
# f.write('I love You')
# f.write('I like You')

# with open('abc.txt','r+')as f:
#     data=f.read()
#     print(data)
    
# data='All Students are Stupids'
# f=open('abc.txt','w')
# f.write(data)

# with open('abc.txt','r+') as f:
#     data=f.read()
#     print(data)
#     print(f.tell())
#     f.seek(17)
#     f.write('Gems!!!')
#     f.seek(0)
#     data=f.read()
#     print(data)

# import os,sys
# fname=input('Enter the filename:>>')
# if(os.path.isfile(fname)):
#     print('File Exist')
#     f=open(fname,'r')
# else:
#     print('File not exist')    
#     sys.exit(0)


# lcount,wcount,chcount=0,0,0
# for line in f:
#     lcount+=1
#     chcount+=len(line)
#     words=line.split()
#     wcount+=len(words)
# print(lcount,wcount,chcount)    


# f1=open('animal.jpg','rb')
# byte=f1.read()

# f2=open('newimage.jpg','wb')
# f2.write(byte)


# #Handling CSV File:>>

# import csv
# with open('emp.csv','w') as f:
#     w=csv.writer(f)
#     w.writerow(['Empno','Ename','Esal'])
#     n=int(input('Enter the number of employee'))
#     for i in range(n):
#         eno=input('Enter the employee no:>>')
#         ename=input('Enter the employee name:>>')
#         esal=input('Enter the employee salary:>>')
#         w.writerow([eno,ename,esal])

# print('Data Stored Sucessfully')

# import csv
# f=open('emp.csv','r')
# r=csv.reader(f)
# data=list(r)

# for line in data:
#     for words in line:
#         print(words)


# from zipfile import *

# f=ZipFile('files.zip','w',ZIP_DEFLATED)
# f.write('cricket.txt')
# f.write('football.txt')
# f.write('tennis.txt')
# f.write('badminton.txt')


# f=ZipFile('files.zip','r',ZIP_STORED)
# names=f.namelist()
# for name in names:
#     print(name)
#     print('Content inside the file')
#     f=open(name,'r')
#     data=f.read()
#     print(data)



# print(os.getcwd())
# os.makedirs('Abhijeet/Kumar')
# os.removedirs('Abhijeet/Kumar')
# os.rmdir('Abhijeet/Kumar')

# print(os.listdir('.'))
# print(os.walk('.'))

# import os

# for dirpath, dirnames, filenames in os.walk(r'D:\PythonRevision'):
#     print('Current Directory:', dirpath)
#     print('Dirnames:', dirnames)
#     print('Filenames:', filenames)


import pickle
class Employee:
    def __init__(self,eno,ename,esal):
        self.eno=eno
        self.ename=ename
        self.esal=esal
    def display(self):
        print(self.eno)    
        print(self.ename)   
        print(self.esal)

with open('emp.pkl','wb') as f:
    pickle.dump(Employee(101,'Abhijeet',2000),f)           

with open('emp.pkl','rb') as f:
    load_data=pickle.load(f)    
    load_data.display()
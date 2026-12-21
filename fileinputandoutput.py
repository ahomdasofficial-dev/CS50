#File i/0 in python


#python can be used to perform operations on a file (read or write data)


#open , read and close file

# f=open("demo.txt","r")
# data=f.read()
# print(data)
# print(type(data))
# f.close()


#file i/0 in python


#python can be used to perform operation on a file

#types of file
#text files: .txt,.docx,.log etc

#binry files:
#mp4, .mov, .png. .jpeg etc.

#we have to open a file before reading or writing


# f=open("demo.txt","r")
#file i/0 in python


#python can be used to perform operations on a file(read and write data)

#types of all files

#.txt,.docx,.log etc.

#python can be used to perform operations on a file.(read and write data)

#we have to open a file before reading or writing

# f=open("demo.txt", "r")
# data=f.read()
# print(data)
# print(type(data))
# f.close()



#"r" for reading
#'w' for open for writing, truncating the file first
#'x' create a new file and open it for writing
#'a' open for writing, appending to the end of the file if it exists
#'b' binary mode
#'t' text mode(default)
#open a disk file for updating(reading and writing)


#with syntax

# with open("demo.txt","a") as f: #alias 
#     data=f.read()
#     print(data)

# with open("demo.txt", "w")as f: 
#     f.write("newdata")



#deleting a file

#using the os module

#module (like a code library)


# import os
# os.remove("demo.txt")


# with open("practice.txt","w") as f:
#     f.write("hi everyone\n we are learing file i/o")
#     f.write("using java.\n i like programming using java")




#python can be used to perform opeartions on a file

#typess of all files

#types of files

#text files: .txt, .docx, .log etc.

#binary files: .mp4, .mov, .png, .jpeg etc.

#we have open a file before reading or writing

# f=open("practice.txt", "r")
# data = f.read()
# print(data)
# f.close()



# f=open("practice.txt","r")
# data=f.read()
# print(data)

# line1=f.readline()
# print(line1)
# line2=f.readline()
# print(line2)


#line by line


# f=open("practice.txt","a")
# f.write("this is a new line\nthen i get into the situation") #overwrites the entire file
# f.close

# f=open("demo.txt","w+")
# data=f.write("my name is ahom das\n And i am currently doing bca")
# data1=f.read()
# print(data1)



# with open("demo.txt","r+")as f:
#     data=f.read()
#     f.write("abdc")
#     print(data)





#deleting a file

#using os module

#module (like a code library) is file written by another programmer that generally a function we can use

# import os 
# os.remove("demo.txt")



# with open("practice.txt","r")as f:
#     data=f.read()
# new_data=data.replace("java","python")
# print(new_data)


#waf that replace all occurrences of "java" with "python " in above file




# def checkforword():
#     word="learning"
#     with open("practice.txt","r")as f:
#         data=f.read()
#         if (data.find(word) !=-1):
#           print("found")
#         else:
#            print("not found")


#waf to find in which line of the file does the word "learning"
#occur first print =1 if word not found

# def check_word():
#     word="learning"
#     data=True
#     with("practice.txt","r")as f:
#         while data:
#             data=f.readline()




#function in python

#block of statements that perform a specific task

# def cal_sum(a,b):
#     sum=a+b
#     print(sum)
#     return sum

# cal_sum(1,2)



# def func_name(a,b):
#     sum a+b
#     print(sum)


#function defination


# def  calc_sum(a, b):
#     return a+b

# sum=calc_sum(1, 2) #function call; arguments
# print(sum)

# def print_hello():
#     print("hello")

# print_hello()



#average of 3 numbers

# def calc_avg(a,b,c):
#     sum=a+b+c
#     avg=sum/3
#     print(avg)
#     return avg

# calc_avg(98,97,95)




#python can be used to perform operations on a file (read , write data)

#test files: .txt,.docx,.log etc.
#binary files: .mp4,.mov,.png,.jpeg etc.

#python can be used to perform operations on a file (read and write data)

#we have to open  file before reading or writing

# with open("book.txt","rt")as f:

# with open ("practice.txt", "r+") as f:
   
#     data = f.read()
#     print(data)



#deleting a file

#using the os module

#module (like a code library ) is a file writte by another programmer 



# import os 
# os.remove("practice.txt")


# with open("Practice.txt","w") as f:
#     data=f.write("hi everyone\nwe are learning File I/O \nusing Java.\nI like programming Java.")
#     print(data)



#waf that replace al occurrence of "java " with "python" in above file

# def java_python():
#     with open("Practice.txt","r")as f:
#         Data = f.read()
#     New_data = Data.replace("Java","python")
#     print(New_data)
#     with open("Practice.txt","w")as f:
#             Data = f.write(New_data)


# def word_exist():
#     with open("practice.txt","r")as f:
#         data= f.read()
#         word="learning"
#         if(data.find(word) !=-1):
#             print("found")
#         else:
#             print("not found")

# word_exist()





# def check_word():
#     word ="learning"
#     data=True
#     line_no=1
#     with open("Practice.txt","r")as f:
#         while data:
#             data= f.readline()
#             if(word in data):
#                 print(line_no)
#             line_no +=1

# check_word()



#Deloitte NLA 2026

#Deloitte NLA


               #Quant and Logical 
               #English
               #Technical Skills
               #Coding
               #Total




# def reverse_string(input_string: str) -> str:
#     """
#     Function to reverse a given string using for loop.
#     Args:
#          input_str(str):The string to be reverse
#     """



#loops in python

#loops are used to repeat instructions
#while loops

# #while condition:
# i=1
# while i<=5:
#     print("hello")
#     i+=1

# def loop():
#     i=1
#     while i<=5:
#         print("hello")
#         i+=1
# loop()


# def loop5to100():
#     i=5
#     while i<=100:
#         print(i)
#         i+=1
# loop5to100()




# def recursionloop5to100(n):
    
#     if(n>100):
#         return
#     print(n)
#     recursionloop5to100(n+1)

# recursionloop5to100(5)  
  


# def fivetoone_num(i):
    
#     while i>=1:
#         print(i)
#         i-=1

# fivetoone_num(7)



# def sevento1usingrecursion():
#     i=7
#     while i>=1:
#         print(i)
#         i-=1
    
# sevento1usingrecursion()
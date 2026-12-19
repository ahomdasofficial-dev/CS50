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













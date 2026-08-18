# import pandas as pd
# df = pd.read_csv("exam.csv")
# maxdept = df[df["department"] == "Data Science"]
# highmax = maxdept[maxdept["score"] == 88]
# print(highmax[["name", "score","level"]])

#Elijah_is_an_animal= [1,9,10,3,5,4,6,8,7,2]
#Elijah_is_an_animal.append(23)
#Elijah_is_an_animal.remove(7)
#Elijah_is_an_animal.sort()
#print (Elijah_is_an_animal)

# A=[1,2,3,4,5,6]
# for x in A:
#     if x %2==0:
#         print(x)

# A=2
# B=3
# C=A+B
# print (C)

# num1=float(input("Enter number:"))
# num2=float(input("Enter second num:"))
# inioluwa=num1 + num2
# print (inioluwa)



# index with strings & integer
# num=[1,2,3,4,5,6,7]
# print(num[3])
# alp=["a","b","c","d"]
# a=alp[3]
# print(a)

# from tkinter import *
# from tkinter import messagebox

# def calculator():
#     num1 = float(txtnum1.get())
#     num2 = float(txtnum2.get())
#     result = num1 + num2
#     answer.delete(0, END)
#     answer.insert(0, result)
# root = Tk()
# root.title("Ordinary Calculator")
# root.geometry("500x500")
# num1 = Label(root, text="Num1", font=("Arial",15))
# num1.grid(row=0, column=0, padx=10, pady=10)
# txtnum1 = Entry(root, font=("Arial",15))
# txtnum1.grid(row=0, column=1, padx=10, pady=10)
# num2 = Label(root, text="Num2", font=("Arial",15))
# num2.grid(row=1, column=0, padx=10, pady=10)
# txtnum2 = Entry(root, font=("Arial",15))
# txtnum2.grid(row=1, column=1, padx=10, pady=10)
# answerLabel = Label(root, text="Answer")
# answerLabel.grid(row=2, column=0, padx=10, pady=10)
# answer = Entry(root)
# answer.grid(row=2, column=1, padx=10, pady=10)
# btn = Button(root,text="Calculate",command=calculator,bg="blue",fg="white",relief=RAISED, font=("Arial",10))
# btn.grid(row=3, column=0, columnspan=2, pady=10)
# root.mainloop()

# actions=["Type paragraph","Change font size","insert image"]
# last_action=actions.pop()
# print(f"Undoing action:{last_action}")
# print(f"Remaining actions:{actions}")

# username=input("Enter your name:")
# print ("Welcome to my website ",username)

# import matplotlib.pyplot as plt
# months = ["Jan", "Feb", "Mar", "Apr"]
# sales = [20, 35, 15, 40]
# plt.bar(months, sales)
# plt.title("Monthly Sales")
# plt.xlabel("Month")
# plt.ylabel("Sales")
# plt.show()


# import matplotlib.pyplot as plt
# labels = ["Python", "Java", "C++", "JavaScript"]
# sizes = [40, 25, 20, 15]
# plt.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=140)
# plt.title("Programming Language Popularity")
# plt.show()

# import matplotlib.pyplot as plt
# x = [1, 2, 3, 4, 5]
# y = [10, 15, 8, 20, 18]
# plt.plot(x, y, marker=".")
# plt.title("Line Chart with Markers")
# plt.xlabel("X-axis")
# plt.ylabel("Y-axis")
# plt.show()

# import matplotlib.pyplot as plt
# marks = [45, 50, 55, 60, 62, 65, 70, 72, 75, 80, 82, 85, 90, 95]
# plt.hist(marks)
# plt.title("Students' Marks")
# plt.xlabel("Marks")
# plt.ylabel("Frequency")
# plt.show()

# for x in range (1,50):
#     print("ini")

# for i in range (1,11):
#     print ("ini")

# while True:
#  myname="sam"
#  print (myname)

f=desmodnd
b=ini
c=f+b
print (c)
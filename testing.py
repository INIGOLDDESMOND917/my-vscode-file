# import pandas as pd
# df = pd.read_csv("rainfall.csv")
# month_counts = df["Month"].value_counts()
# for month, count in month_counts.items():
#     if count > 5:
#         print(f"\nHigh rainfalls in {month}: {count}")
#         dates = df[df["Month"] == month]["Date"]
#         for date in dates:
#             print(date)




# import pandas as pd
# df = pd.read_csv("rainfall.csv")
# month_counts = df["Month"].value_counts()
# for month, count in month_counts.items():
#      if count > 5:
#          print(f"High rainfalls in {month}: {count}")




# import pandas as pd
# df = pd.read_csv('rainfall.csv')
# array = []                  
# A = df["Month"].count()
# B = df["Month"].max()
# C = df["Month"].min()
# D = df[df["Month"] == "January"]["Month"].count()
# E = df[df["Month"] == "February"]["Month"].count()
# F = df[df["Month"] == "March"]["Month"].count()
# G = df[df["Month"] == "April"]["Month"].count()
# H = df[df["Month"] == "May"]["Month"].count()
# I = df[df["Month"] == "June"]["Month"].count()
# J = df[df["Month"] == "July"]["Month"].count()
# K = df[df["Month"] == "August"]["Month"].count()
# L = df[df["Month"] == "September"]["Month"].count()
# M = df[df["Month"] == "October"]["Month"].count()
# N = df[df["Month"] == "November"]["Month"].count()
# O = df[df["Month"] == "December"]["Month"].count()
# array.append(D)
# array.append(E)
# array.append(F)
# array.append(G)
# array.append(H)
# array.append(I)
# array.append(J)
# array.append(K)
# array.append(L)
# array.append(M)
# array.append(N)
# array.append(O)
# months = [
#     ("January", D),
#     ("February", E),
#     ("March", F),
#     ("April", G),
#     ("May", H),
#     ("June", I),
#     ("July", J),
#     ("August", K),
#     ("September", L),
#     ("October", M),
#     ("November", N),
#     ("December", O)
# ]
# for month, rainfall in months:
#     if rainfall > 5:
#         print(f"high rainfalls in {month}: {rainfall}")



#import pandas as pd
#df = pd.read_csv("exam.csv")
#print(df)
#highest = df["score"].max()
#print("\nHighest Score")
#print(df[df["score"] == highest])
# lowest = df["score"].min()
# print("\nLowest Score")
# print(df[df["score"] == lowest])
# print("\nStudents with 80 and above")
# print(df[df["score"] >= 80])
# print("\nStudents below 20")
# print(df[df["score"] < 20])
# passed = df[df["score"] >= 50]
# print("\nPassed Students")
# print(passed["name"])


#maxdept=df[df["department"]== "Data Science"]
# # print (maxdept["score"].max())
# highmax=maxdept[maxdept["score"]==88]
# print([highmax["name"], highmax["score"]])


#import pandas as pd
#df = pd.read_csv("exam.csv")
#maxdept = df[df["department"] == "Data Science"]
#highmax = maxdept[maxdept["score"] == 88]
#print(highmax[["name", "score","level"]])

# HOW TO LOOK FOR THE AVERAGE SCORE OF STUDENT FROM A CSV FILE
# import pandas as pd 
# passed = df[df["Score"] >= 50]
# print("\nPassed Students")
# print(passed["Name"]) 
# write a code to look for the highest scoer in each depertment
# Highest score in each department
# if "Department" in df.columns:
# 	department_max = df.groupby("Department")["Score"].max()
# 	print("\nHighest score in each Department")
# 	print(department_max)
# else:
# 	print("\nNo 'Department' column found in CSV to compute per-department highs.")


# import pandas as pd
# students = pd.read_csv("exam.csv")
# print(students)
# max_score = students["Score"].max()
# print("\nHighest Score")
# print(students[students["Score"] == max_score])
# min_score = students["Score"].min()
# print("\nLowest Score")
# print(students[students["Score"] == min_score])
# print("\nStudents that scored 80 and above")
# excellent = students[students["Score"] >= 80]
# print(excellent)
# print("\nStudents that scored below 20")
# failed = students[students["Score"] < 20]
# print(failed)
# passed_students = students[students["Score"] >= 50]
# average = passed_students["Score"].mean()
# print("\nAverage Score of Passed Students")
# print(average)
# print("\nNames of Passed Students")
# print(passed_students["Name"])

# import pandas as pd
# df = pd.read_excel("assignment.xlsx")
# df=df["Cost price"].min()
# print(df)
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
# plt.plot(x, y, marker="o")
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


# num1=float(input("Enter number:"))
# num2=float(input("Enter second num:"))
# inioluwa=num1+num2
# print(inioluwa)


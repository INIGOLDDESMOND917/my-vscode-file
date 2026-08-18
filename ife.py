#a=[1,2,3,4,5]
#c=[]
#sum=0
#for x in a:
    #if x %2==1:
      #  sum+=x
      #  c.append(x)
      #  print (c)

import matplotlib.pyplot as plt

s = "C:/Users/INIOLUWA/Desktop/numbers.txt"
z = "C:/Users/INIOLUWA/Desktop/second number.txt"

numbers = []
labels = []

# Read numbers
with open(s, 'r') as f1:
    for line in f1:
        numbers.append(int(line.strip()))  # convert to int

# Read labels
with open(z, 'r') as f2:
    for line in f2:
        labels.append(line.strip())

# Plot bar chart
plt.bar(labels, numbers)
plt.title("My Bar Chart")
plt.xlabel("Labels")
plt.ylabel("Values")

plt.show()
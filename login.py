#a = [1,2,3,4,5]
#for b in a:
# print(b)

#B=[1,2,3,4,5,6,7,8,9,10]
#sum=0
#for ini in B:
 #if ini % 2 == 0:
  #sum=sum+ini
  #print(sum)

#a = [1,2,3,4,5]
#b=()
#if b % 1== 0:
#  print(b)

#minutes=1
#while minutes<=60:
#    if minutes== 31:
#        break
#    print ("stop")
#    break

#a =[1,2,3,4,5]
#result= (a[0], a[1], a[2])
#print (*result)

#a=[1,2,3,4,5]
#for  b in a:
#    slice
#    a[2]
#b=a[2]
#print (b)


#a=[1,2,3,4,5]
#b=a[2],a[3]
#print (*b)

#a=[1,2,3,4,5]
#ini= (a[2::])
#print (*ini)

#a = ["a", "b", "c"]
#print(*a[::2])

#a = ["a", "b", "c"]
#b = a[0], a[1]
#print(*b)

#a=[1,2,3,4,5]
#result=(a[3],a[4])
#print(*result)

#a=[2,4,6,8,10,12]
#sum=0
#for x in a:
 # if x %2==0:
#    sum=sum+x
#    print (sum)

import matplotlib.pyplot as plt
a=[1,2,3,4,5]
b=[6,7,8,9,10]
plt.pie (a,b)
plt.title ("visualization")
plt.ylabel("a")
plt.xlabel("b")
plt.show ()

#import matplotlib.pyplot as plt
#machine_head_value=["temprature","oil","vibration"]
#machine_variability=[60,50,30]
#plt.bar(machine_head_value,machine_variability)
#plt.title("visualization")
#plt.ylabel("machine_head_value")
#plt.xlabel("machine_variability")
#plt.show()


# import matplotlib.pyplot as plt
# import matplotlib.animation as animation
# machine_head_value = ["temperature", "oil", "vibration"]
# machine_variability = [60, 50, 30]
# fig, ax = plt.subplots()
# def update(frame):
#     ax.clear()
#     machine_variability.insert(0, machine_variability.pop())
#     ax.bar(machine_head_value, machine_variability)
#     ax.set_title("Visualization")
#     ax.set_ylabel("Machine Values")
#     ax.set_xlabel("Machine Type")
# ani = animation.FuncAnimation(fig, update, interval=1000)
# plt.show()
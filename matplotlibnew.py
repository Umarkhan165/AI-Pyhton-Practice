# Lab 3
import matplotlib.pyplot as plt
import  numpy as np

x = [1,2,3,4,5]
y= [2,4,6,8,10]

# plt.plot(x,y , color='red')
# plt.grid(True)
# plt.xlabel("x-axis")
# plt.ylabel("y-axis")
# plt.show()

# plt.bar(x,y, color='green')
# plt.grid(True)
# plt.xlabel("x-axis")
# plt.ylabel("y-axis")
# plt.show()

# plt.scatter(x, y, color='red')
# plt.title("Scatter Plot Example")
# plt.xlabel("X-axis")
# plt.ylabel("Y-axis")
# plt.show()

# l = ['math','science','english', 'arts']
# s= [30,45,78,34]
# plt.pie(s,labels=l,autopct="%1.1f%%")
# plt.show()

# Hsistogram
data = np.random.rand(100)
plt.hist(data, bins=20, color='pink',edgecolor='black')
plt.title('Histogram')
plt.show()
import matplotlib.pyplot as plt
import numpy as np
# num1=np.array([1,2,3,4,5])
# num2=np.array([6,7,8,9,10])
# plt.plot(num1,num2,marker='*',ls='-.',color='r',ms=5,mec="blue",linewidth=2,mfc='black')
# plt.scatter(num1,num2,color='r')
# plt.bar(num1,num2,color='pink',width=1.5)
# plt.barh(num1,num2,color='gray',height=2.5)
# plt.hist(num1,num2,color='gray')
# plt.pie(num1)
# plt.xlabel("X-axis")
# plt.ylabel("Y-axis")
# plt.title("LINE GRAPH")
# # plt.grid(color='gray',ls='-')
# plt.show()

#another example
arr1=np.array([1,2,3,4])
data=['A','B','C','D']
plt.pie(arr1,labels=data,colors=['pink','lightblue','lightgreen','orange'],explode=[0.05,0.05,0.05,0.05],radius=1.5,shadow=True,startangle=90)
plt.legend()
plt.show()

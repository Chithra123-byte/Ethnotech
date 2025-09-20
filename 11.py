import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
df=pd.read_csv("IRIS.csv")
print(df)
# print(df.head())
# print(df.tail())
# print(df.describe())
# print(df.info())
# plt.plot(df["sepal_length"],"-*",color="r",ms=5)
# plt.plot(df["sepal_width"],"-o",color="blue",ms=5)
# plt.plot(df["petal_length"],"-+",color="green",ms=5)
# plt.plot(df["petal_width"],"--s",color="orange",ms=5)
# plt.title("IRIS DATASET")
# plt.legend(["sepal_length","sepal_width","petal_length","petal_width"])
# plt.grid()
# plt.xlabel("Sepal length")
# plt.ylabel("Sepal width")
# plt.show()

# # scatter
# plt.scatter(df["sepal_length"],df["sepal_width"],
# c=df["species"].astype('category').cat.codes,cmap='viridis',s=5)
# plt.grid()
# plt.xlabel("Sepal length")
# plt.ylabel("Sepal width")
# plt.title("IRIS DATASET")   
# plt.show()

# # histogram
# plt.hist(df["sepal_length"],color="r",bins=10,alpha=0.5)
# plt.hist(df["sepal_width"],color="b",bins=10,alpha=0.5)
# plt.hist(df["petal_length"],color="g",alpha=0.5,bins=10)
# plt.hist(df["petal_width"],color="orange",alpha=0.5,bins=10)
# plt.title("IRIS DATASET")   
# plt.legend(["sepal_length","sepal_width","petal_length","petal_width"])
# plt.grid()
# plt.xlabel("Value")
# plt.ylabel("Frequency")
# plt.show()

# # bargraph
# plt.barh(df["species"],df["sepal_length"],color=["r",'g','pink'],alpha=0.5)   
# plt.bar(df["species"],df["sepal_width"],color="b",alpha=0.5)
# plt.bar(df["species"],df["petal_length"],color="g",alpha=0.5)
# plt.bar(df["species"],df["petal_width"],color="orange",alpha=0.5)
# plt.title("IRIS DATASET")   
# plt.legend(["sepal_length","sepal_width","petal_length","petal_width"])
# plt.grid()  
# plt.xlabel("Species")
# plt.ylabel("Value")
# plt.show()

#piechart
plt.pie(df["species"].value_counts(),labels=df["species"].unique(),autopct='%1.1f%%',colors=['pink','lightblue','lightgreen'],shadow=True,startangle=90)
plt.axis('equal')
plt.title("Iris species distribution")
plt.show()



import pandas as pd
import numpy as np
data={
    "Name":["chithra","chaithra","Hrshi","mukta","bhavi","deecha","dhanya","pavi"],
    "Age":[19,20,19,20,20,20,20,20],
    "Address":["bangalore","mangalore","mysore","bangalore","mangalore","mysore","bangalore","mangalore"]
}
df=pd.DataFrame(data)
print(df)
#inspecting the dataframe
print(df.head())
print(df.tail())
print(df.info())
print(df.describe())
print(df.columns)
print(df.values)
print(df.size)
print(df.index)
print(df.dtypes)
print(df.shape)

#selecting dataframe
print(df[["Name","Age"]])
print(df.iloc[2:3])
print(df.loc[3])

#filtering
print(df[df["Age"]>19])

print(df[(df["Age"]>19) & (df["Address"]=="bangalore")])
df["CGPA"]=[9.5,9,8,9.1,9.3,9.4,9.2,9.0]
print(df)
df["gender"]=["F","F",np.nan,"F","F","F","F","F"]
print(df)
print(df.dropna(inplace=True))
print(df.sort_values(by='CGPA',ascending=True))
print(df.to_csv("df1.csv"))

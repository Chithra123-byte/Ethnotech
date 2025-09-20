import pandas as pd
df=pd.read_csv('IRIS.csv')
print(df.head())

#grouping and aggregatin Examples
# print("\n Average of SepalLength by species:")
# print(df.groupby("species")["sepal_length"].mean())
# print("\n Max of  Sepal_length by species:")
# print(df.groupby("species")["sepal_width"].max())
# print("\n Mean of  petal_length species:")
# print(df.groupby("species")["petal_length"].mean())
# print("\n Min of Sepal_length by species:")
# print(df.groupby("species")["sepal_length"].min())
#by agg
# print(df.groupby("species").agg({"sepal_length":["mean","max","min"]}))
# print(df.groupby("species").agg({"petal_length":["mean","max","min"]}))

# #pivoting
# p=df.pivot_table(values=["sepal_length","petal_length"],index="species", aggfunc="mean")
# print(p)

# #joining and merging
# species_info=pd.DataFrame({
#     "species":["Iris-setosa","Iris-versicolor","Iris-virginica"],
#     "Family":["Iridaceae","Iridaceae","Iridaceae"]
#     })
# merged=pd.merge(df,species_info,on="species",how="left")
# print(merged.head())

#Statistical Analysis
print(df["sepal_length"].mode())
print(df["sepal_length"].std())
print(df["sepal_length"].var())
print(df["sepal_length"].median())
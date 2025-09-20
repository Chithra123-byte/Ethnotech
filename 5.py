import pandas as pd
data={"StudentID":[1,2,3,4,5],
      "Name":['Alice','Bob','Charlie','David','Emma'],
      "Age":[20,22,21,23,20],
      "Department":['CSE','ECE','ME','CSE','EEE'],
      "GPA":[8.2,7.5,6.8,9.0,8.5],
      "City":['New York','Chicago','Boston','New York','Houston']}
df=pd.DataFrame(data)
# print(df)
# print("Original DataFrame:")
# print(df)
#Sorting by multiple columns(Department,the GPA descending order)
# print(df.sort_values(by=['Department','GPA'],ascending=[True,False]))
# print(df.sort_values(by='GPA',ascending=False))
# print(df[df['GPA']>8.0])
# a_df=df[df['GPA'] >=9.0][['Name','Department']]
# print(a_df)
#slicing 
# print(df.iloc[0:4])
# print(df.iloc[3:])
# print(df.T)
student={
      "StudentID":2,
      "Name":"chithra",
      "Age":22,
      "Department":"CSE",
      "GPA":9.0,
      "City":"manglore"
      
}
print(df._append(student,ignore_index=True))

#truncating
print(df.truncate(after=4))
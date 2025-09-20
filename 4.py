import pandas as pd
import numpy as np
set={"CustomerID":[1,2,3,4,5,6,7,8,9,10],
     "FirstName":["john","jane","bob","john","alice","\"maria\"","tom","sara","CHEN","Jhon"],
     "LastName":["doe","Smith","WILIAMS","doe",np.nan,"Garcia","O Malley",np.nan,"WANG","van Dyke"],
     "Age":[28.0,np.nan,45.0,28.0,34.0,29.0,41.0,29.0,np.nan,50],
     "City":["New York","Los Angeles",np.nan,"New York","San Antonio","MIAMI","Boston","seattle",np.nan,"St.Louis"],
     "SignUpDate":["01/05/2023","22/02/2023","15/03/2023","01/05/2023","18/04/2023","01/07/2023","31/12/2022","06/15/2023","05/05/2013","07/04/2023"]}
df=pd.DataFrame(set)
df_dup=df.drop_duplicates(inplace=False)
df_dup=df.drop_duplicates(["FirstName", "LastName", "Age", "City", "SignUpDate"],inplace=False,ignore_index=True)

print("\n After removing duplicates:")
# print(df_dup)
# print(pd.DataFrame(set))
#fix names remove quotes
df['FirstName']=df['FirstName'].str.replace('"','').str.title().str.strip()
df['LastName']=df['LastName'].fillna('Unknown').str.title().str.strip()
# print("\n After fixing names:")
# print(df)
#handle NULLs
df['Age']=df['Age'].fillna(df['Age'].mean())
df['City']=df['City'].fillna('Unknown').str.title().str.strip()

print("\n After handling NULLs:")
print(df)
#standardize date format
df['SignUpDate']=pd.to_datetime(df['SignUpDate'],errors='coerce',dayfirst=True).dt.strftime('%d-%m-%Y')
# print("\n After standardizing date format:")
print(df)
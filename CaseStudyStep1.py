import pandas as pd

Border ="-"*30
################################################
#step 1: load the data set 
################################################

print(Border)
print("Step 1:Load the dataset")
print(Border)

Datapath="iris.csv"

df= pd.read_csv(Datapath)

print("Dataset loaded succesfully")
print("Initial entries from dataset are.:")
print(df.head())

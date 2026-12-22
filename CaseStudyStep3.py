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

################################################
#step 2: Data Analysis (EDA)
################################################

print(Border)
print("setp2 : Data Analysis (EDA)")
print(Border)

print("Shape of dataset:",df.shape)

print("Column names:",list(df.columns))

print("Missing value per column:")
print(df.isnull().sum())

print("Class distribution (species count)")
print(df["species"].value_counts())

print("statistical report of dataset:")
print(df.describe())


################################################
#step 3: Decide independent and dependent variables
################################################

print(Border)
print("step 3: Decide independent and dependent variables")
print(Border)

#x : Independent Variable/features
#Y : Dependent Variable/Labels

feature_cols=[
    "sepal length (cm)",
    "sepal width (cm)",
    "petal length (cm)",
    "petal width (cm)"
]

X = df[feature_cols]
Y = df["species"]

print("X Shape: ",X.shape)
print("Y Shape: ",Y.shape)
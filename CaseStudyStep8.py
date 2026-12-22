import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split

from sklearn.tree import DecisionTreeClassifier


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

################################################
#step 4: Visuslisation of Dataset
################################################

print(Border)
print("step 4: Visuslisation of Dataset")
print(Border)

#Scatter plot
plt.figure(figsize(7,5))

for sp in df["species"].unique():
    temp = df[df["species"]==sp]
    plt.scatter(temp["petal length (cm)"],temp["petal width (cm)"],label = sp)

plt.title("Marvellous iris Case Study")

plt.xlabel("petal length (cm)")
plt.ylabel("petal width (cm)")

plt.legend()
plt.grid()
plt.show()

################################################
#step 5 : split the dataset for training and testing
################################################

print(Border)
print("step 5 : split the dataset for training and testing")
print(Border)

X_train , X_test , Y_train , Y_test = train_test_split(X,Y, test_size=0.5,random_state=42)

print("Dataset splitting  activity done")

print("X:",X.shape)
print("y:",Y.shape)

print("X_train :",X_train.shape)    #75,4
print("Y_test",Y_test.shape)        #75,4

print("X_train :",X_train.shape)    
print("Y_test",Y_test.shape)

################################################
#step 6 : Build the model
################################################

print(Border)
print("step 6 : Build the model")
print(Border)

model = DecisionTreeClassifier(max_depth=5)

print("model gets created successfully")

################################################
#step 7: train the model
################################################

print(Border)
print("")
print(Border)

model.fit(X_train,Y_train)
print("model trained ")

################################################
#step 8:test the model
################################################

print(Border)
print("")
print(Border)

Y_pred = model.predict(X_test)

print("Model testing done")

print("Expected ans :")

print(Y_test)

print("predicted answer:")
print(Y_pred)





from sklearn.datasets import load_iris

def main():
    print("-"*30)
    print("Iris classification Case Study")
    print("-"*30)

    Dataset= load_iris()

    #MetaData of the dataset
    print("Independant variables are:")
    print(Dataset.feature_names)
    print("Length of independant variables:",len(Dataset.feature_names))
    print("dependant variables are:")
    print(Dataset.target_names)
    print("Length of dependant variables:",len(Dataset.target_names))


if __name__ == "__main__":
    main()
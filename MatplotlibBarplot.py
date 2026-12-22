import matplotlib.pyplot as plt

def main():
    language = ["C","C++","Java","Python"]
    students= [30,40,35,55]

    plt.bar(
        language,
        students,
        width=0.6,                  #width of bars
        edgecolor="black",          #border color of bars
        linewidth =1,               #wifth of bar border
        alpha = 0.8,                #transperncy 0.0 to 0.9
        label="Students"            #legend text
    )

    plt.title("Marvellous Bar Plot")
    plt.xlabel("language")
    plt.ylabel("students")
    plt.legend()
    plt.show()
if __name__ == "__main__":
    main()
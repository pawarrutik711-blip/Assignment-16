# write a program which accept n numbers from user and store it in list return the minimum number from list
from functools import reduce
minimum = lambda no1, no2 : no1 if no1 < no2 else no2

def main():
    data = []
    n = int(input("Enter the number of elements:"))
    for i in range(n):
        data.append(int(input(f"Enter the {i+1} number:")))

    print("The list of element is:", data)

    ret = reduce(minimum,data)

    print("The minimum number in list is:",ret)
                



if __name__ == "__main__":
    main()
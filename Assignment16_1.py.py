# write a program which accept n numbers from user and store it in list return the addition of all elements from that list
from functools import reduce
addition = lambda no1, no2 : no1 + no2

def main():
    data = []
    n = int(input("Enter the number of elements:"))

    for i in range(n):
        data.append(int(input(f"enter element no {i+1}:")))

    print("The list of elements are:", data)

    ret = reduce(addition,data)
    print("The addition of element is:",ret)

    


if __name__ == "__main__":
    main()
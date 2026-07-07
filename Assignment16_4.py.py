# write a program which accept n numbers from user and store it in list accept one another number from user and return frequency of that number from list 


def main():
    data = []
    n = int(input("Enter the number of elements:"))

    for i in range(n):
        data.append(int(input(f"Enter the {i+1} number:")))
    print("The list of element is:", data)

    num = int(input("Enter the element to search:"))

    frequency = data.count(num)
    print(f"The freqency of {num} is:", frequency)    
                



if __name__ == "__main__":
    main()
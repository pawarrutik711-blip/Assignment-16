# write a program which accept n numbers from user and store it in list return addition of all prime numbers from that list main python file accept n numbers from 
# from user and pass each number to chkprime() function which is part of our userdefine module named as marvellous.num name of the function from main python file 
# shuld be listprime()

def checkprime(no):
    if no<= 1:
        return False
    


def main():
    data = []
    n = int(input("enter the number of elements:"))
    for i in range(n):
        data.append(int(input(f"enter the {i+1} element:")))

    print("The list of element is:", data)

    
    
                



if __name__ == "__main__":
    main()
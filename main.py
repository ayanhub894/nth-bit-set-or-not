def is_set(n, number): 
    if n & (1 << number): 
        print("SET") 

    else: 
        print("NOT SET") 

n = int(input("Enter a number: ")) 
number = int(input("Enter the bit number: ")) 
is_set(n, number)
"""Create a Solid Diamond pattern using Python. And the input for this will be an Integer which defines the no. of alphabets.
For Example:
If input is 3, it means the no. of alphabets will be 3 i.e. A, B, C (Image 1)
If input is 5, it means the no. of alphabets will be 5 i.e. A, B, C, D, E (Image 2) 
"""
n = int(input("Please enter a number: "))

rows = list(range(n)) + list(range(n-2,-1,-1))

for i in rows:
    sp = " " * (n-i-1)
    letters = " ".join(chr(65+j) for j in range(i+1))
    print(f"{sp}{letters}")

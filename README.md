# Techincalround2

Question Given - 
Create a Solid Diamond pattern using Python. And the input for this will be an Integer which defines the no. of alphabets.
For Example:
If input is 3, it means the no. of alphabets will be 3 i.e. A, B, C
If input is 5, it means the no. of alphabets will be 5 i.e. A, B, C, D, E 

Code executed:
```
n = int(input("Please enter a number: "))

rows = list(range(n)) + list(range(n-2,-1,-1))

for i in rows:
    spaces = " " * (n-i-1)
    letters = " ".join(chr(65+j) for j in range(i+1))
    print(f"{spaces}{letters}")
```
    

Attached here is the image for reference:


<img width="730" height="416" alt="Screenshot 2026-12-07 104006" src="https://github.com/user-attachments/assets/2d0d09df-6aa1-46a7-b863-0d136b081892" />

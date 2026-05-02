N = int(input("Enter the number of how many digits you want to find there is:"))
Count = 0
while N < 0:
    N = N // 10
    Count += 1
n = 1
Count = 1
N = 0
if N >= Count:
    print("Your number has",N)
def tail_sum(n, acc=0):
    if n == 0:
        return acc
    return tail_sum(n - 1, acc + n)

def tailrec(n, num):
    if n > num:
        return
    print(n)
    tailrec(n + 1, num)

def incdec(n, num):
    if n < 1 or n > num:
        return
    print(n)
    incdec(n - 1, num)
    print(n)

input("Tail recursion - the last action is the recursive call with an accumulator. Press enter ")
print(" tail_sum(4) =", tail_sum(4), " = 4 + 3 + 2 + 1")
print(" tail_sum(5) =", tail_sum(5), " = 5 + 4 + 3 + 2 + 1")

n = int(input("Enter a number (try 3 or 6): "))
guess = input("tail_sum adds n to acc at each step - acc builds as n counts down. Enter your guess or press Enter: ")
print(" tail_sum(" + str(n) + ") =", tail_sum(n), " your guess:", guess)

print("\n--- Count Up (1 to n) ---")
n = int(input("Enter n to print 1 to n: "))
tailrec(1, n)

print("\n--- Decreasing then Increasing ---")
n = int(input("Enter any number n: "))
incdec(n, n)

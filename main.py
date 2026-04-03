def factorial(x):
    if x == 0 or x == 1:
        return 1
    else:
        return x * factorial(x - 1)
x = int(input("enter number for factorial: "))
result = factorial(x)

print("Factorial result:", result)


def exp_x(x, n):
        result = 0

        for i in range(n):
            term = ((-1) ** i) * (x ** (2 * i)) / factorial(2 * i)
            result += term

        return result

x = float(input("x: "))
n = int(input("n: "))


print(exp_x(x, n))



total = 0
def geometric(n, r):
    global total

    if n < 0:
        return 1

    total = total + (r ** n)
    geometric(n - 1, r)


n = int(input("n: "))
r = int(input("r: "))

geometric(n, r)

print("Result: ", total)
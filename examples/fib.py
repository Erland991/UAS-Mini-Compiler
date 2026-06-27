def fibonacci(n):
    a = 0
    b = 1
    counter = 0
    while (counter < n):
        print(a)
        temp = a
        a = b
        b = (temp + b)
        counter = (counter + 1)
print('Fibonacci Sequence (first 8 numbers):')
fibonacci(8)
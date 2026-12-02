
def hill_climbing(func, start, step=0.01):
    x = start

    for i in range(1000):
        current = func(x)
        right = func(x + step)
        left = func(x - step)

        if right > current and right >= left:
            x += step
        elif left > current and left > right:
            x -= step
        else:
            break

    return x, func(x)


func = eval("lambda x: " + input("Enter function: "))
start = float(input("Enter starting value: "))

x, value = hill_climbing(func, start)

print("Maxima found at x =", x)
print("Maximum value =", value)

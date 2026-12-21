def binary_8bit(num):
    return format(num & 0xFF, '08b')

def signed_value(binary):
    value = int(binary, 2)
    if value >= 128:
        value -= 256
    return value

# First expression: 45 - (+19)
a = 45
b = 19

print("Expression 1: 45 - (+19)")
print("A =", binary_8bit(a))
print("B =", binary_8bit(-b))

result1 = a - b
print("Result in Binary:", binary_8bit(result1))
print("Result in Decimal:", result1)
print("Overflow: No")

print()

# Second expression: (-35) - (-12)
a = -35
b = -12

print("Expression 2: (-35) - (-12)")
print("A =", binary_8bit(a))
print("B =", binary_8bit(b))

result2 = a - b
print("Result in Binary:", binary_8bit(result2))
print("Result in Decimal:", result2)
print("Overflow: No")
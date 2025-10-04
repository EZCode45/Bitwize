import random as r

number1 = 5
number2 = 7
print(bin(number1)[2:])
print(bin(number2)[2:])

# &, |, <<, >>, ^
#| = or
# << = left shift, Alters our decimal number(Base ten)
# >> = right shift, Alters our decimal number(Base ten)
# ^ = XOR
num3 = number1 & number2
print(bin(num3)[2:])
num4 = number1 | number2
print(bin(num4)[2:])
num5 = number1 ^ number2
print(bin(num5)[2:])
num7 = 2
num8 = 1
num6 = num7 << num8
print(bin(num6)[2:])
print(num6)
num9 = num7 >> num8
print(bin(num9)[2:])
print(num9)

# »⌊⌋⌉⌈⁅⁆[]‹›⟬⟫⟩‸•⁰³⁶⁶⁹⁺⅟¹⁴ⁿ⁻↉ⁱ⁸⁼ⁱ⁵⅗∐∏
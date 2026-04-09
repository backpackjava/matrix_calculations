import numpy as np

print("\n\nEnter a 2 equations part of a system, one equation at a time. In x + y = sum format please.")
first_equation = input("\nWhat is the first equation?\n")
first_equation = first_equation.replace(" ", "")
second_equation = input("\nWhat is the second equation?\n")
second_equation = second_equation.replace(" ", "")

x_coeff_first = 0;
y_coeff_first = 0;
x_coeff_second = 0;
y_coeff_second = 0;

const_first = 0;
const_second = 0;

# Find coefficient of x in first equation
if first_equation.find("x") == 1:
    x_coeff_first = first_equation[0]
elif first_equation.find("x") == 2:
    x_coeff_first = first_equation[0] + first_equation[1]
elif first_equation.find("x") == 0:
    first_equation = first_equation[:0] + "1" + first_equation[0:]
    x_coeff_first = 1

# Find coefficient of y in first equation
if len(str(x_coeff_first)) == 1:
    if first_equation.find("y") == 4:
        y_coeff_first = first_equation[3]
    elif first_equation.find("y") == 5:
        y_coeff_first = first_equation[3] + first_equation[4]
elif len(str(x_coeff_first)) == 2:
    if first_equation.find("y") == 5:
        y_coeff_first = first_equation[4]
    elif first_equation.find("y") == 6:
        y_coeff_first = first_equation[4] + first_equation[5]

# Find constant in first equation
if first_equation[first_equation.find("=") + 1] == first_equation[-1]:
    const_first = first_equation[-1]
else:
    const_first = first_equation[-2] + first_equation[-1]

# Find coefficient of x in second equation
if second_equation.find("x") == 1:
    x_coeff_second = second_equation[0]
elif second_equation.find("x") == 2:
    x_coeff_second = second_equation[0] + second_equation[1]
elif second_equation.find("x") == 0:
    second_equation = second_equation[:0] + "1" + second_equation[0:]
    x_coeff_second = 1

# Find coefficient of y in second equation
if len(str(x_coeff_second)) == 1:
    if second_equation.find("y") == 4:
        y_coeff_second = second_equation[3]
    elif second_equation.find("y") == 5:
        y_coeff_second = second_equation[3] + second_equation[4]
elif len(str(x_coeff_second)) == 2:
    if second_equation.find("y") == 5:
        y_coeff_second = second_equation[4]
    elif second_equation.find("y") == 6:
        y_coeff_second = second_equation[4] + second_equation[5]

# Find constant in second equation
if second_equation[second_equation.find("=") + 1] == second_equation[-1]:
    const_second = second_equation[-1]
else:
    const_second = second_equation[-2] + second_equation[-1]

# print(str(x_coeff_first) + "x" + "+" + str(y_coeff_first) + "y" + "=" + str(const_first))
# print(str(x_coeff_second) + "x" + "+" + str(y_coeff_second) + "y" + "=" + str(const_second))

left_matrix = np.array([[x_coeff_first, y_coeff_first], [x_coeff_second, y_coeff_second]])
right_matrix = np.array([[const_first], [const_second]])
augmented_matrix = np.array([[x_coeff_first, y_coeff_first, const_first], [x_coeff_second, y_coeff_second, const_second]])

# print(augmented_matrix)

# Matrix elimination
multiply_num = float(augmented_matrix[1][0])/float(augmented_matrix[0][0])
x_coeff_first_multiplied = float(augmented_matrix[0][0]) * float(multiply_num)
y_coeff_first_multiplied = float(augmented_matrix[0][1]) * float(multiply_num)
const_first_multiplied = float(augmented_matrix[0][2]) * float(multiply_num)

# print(multiply_num)

x_coeff_second = float(augmented_matrix[1][0]) - float(x_coeff_first_multiplied)
y_coeff_second = float(augmented_matrix[1][1]) - float(y_coeff_first_multiplied)
const_second = float(augmented_matrix[1][2]) - float(const_first_multiplied)

calculated_matrix = np.array([[x_coeff_first, y_coeff_first, const_first], [x_coeff_second, y_coeff_second, const_second]])

# print(calculated_matrix)

# Now, we know it is upper triangular so we know there is a zero in row 2 column 1 (augmented_matrix[1][0])
# Back substitution

y = float(const_second)/float(calculated_matrix[1][1])
x = (float(calculated_matrix[0][2]) - (float(calculated_matrix[0][1]) * y))/float(calculated_matrix[0][0])

print("\nx = " + str(x))
print("y = " + str(y))
import math

# You choose all three values yourself (no training data, no fit)
b0 = -3.0      # Intercept
b1 = 0.8       # Coefficient
x = 5.5        # Study hours of the new student

threshold = 0.5

# Step 1: Mathematical score
z = b0 + b1 * x

# Step 2: Sigmoid converts the score into a probability
pass_probability = 1 / (1 + math.exp(-z))
fail_probability = 1 - pass_probability

# Step 3: Threshold converts the probability into a class
prediction = "Pass" if pass_probability >= threshold else "Fail"

print("Intercept (b0)         :", b0)
print("Coefficient (b1)       :", b1)
print("Study hours (x)        :", x)
print("Mathematical score (z) :", round(z, 4))
print("Pass probability       :", round(pass_probability, 4))
print("Fail probability       :", round(fail_probability, 4))
print("Final prediction       :", prediction)

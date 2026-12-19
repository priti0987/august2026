
#password generator with user input
import random
total = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()-+"
length = 5
password = "".join(random.sample(total, length))
print("length of password is: ", length)
print(password)
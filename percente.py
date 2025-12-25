print("Enter Marks Obtained in 4 Subjects: ")

math = int(input("Math: "))
science = int(input("Science: "))
english = int(input("English: "))
history = int(input("History: "))

sum = math + science + english + history
print("Sum of Math, Science, English and History" )

perc = (sum / 400) * 100
print(end="Percentage= ")
print(perc)
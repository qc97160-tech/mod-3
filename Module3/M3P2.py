# M3P2 - Total exam points

# Input
last_name = input("Enter your last name: ")
midterm = float(input("Enter your midterm score: "))
final = float(input("Enter your final exam score: "))

# Process
total = midterm * 0.40 + final * 0.60

# Output
print(f"Last name: {last_name}")
print(f"Total exam points: {total:.2f}")

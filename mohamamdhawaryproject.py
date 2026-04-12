students = int(input("Enter total number of students: "))
teams = students // 4
remaining = students % 4
print("Number of teams of 4:", teams)
print("Students without a team:", remaining)

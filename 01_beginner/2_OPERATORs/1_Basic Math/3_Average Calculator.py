
# ==========================================
# STUDENT MARKS & AVERAGE CALCULATOR
# ==========================================

# Ask the user for marks in 5 subjects.

subject1 = float(input("Enter marks for Subject 1: "))
subject2 = float(input("Enter marks for Subject 2: "))
subject3 = float(input("Enter marks for Subject 3: "))
subject4 = float(input("Enter marks for Subject 4: "))
subject5 = float(input("Enter marks for Subject 5: "))


# Calculate total marks.

total_marks = (
    subject1 + subject2 + subject3 + subject4 + subject5
)


# Calculate average marks.

average = total_marks / 5


# Display the results.

print("\n========== RESULT ==========")
print(f"Total Marks: {total_marks:.2f}")
print(f"Average Marks: {average:.2f}")
print("============================")

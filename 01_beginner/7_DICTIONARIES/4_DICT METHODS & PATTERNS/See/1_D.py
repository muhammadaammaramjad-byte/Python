employees = [
    ("Ali", "Data Analyst"),
    ("Sara", "Developer"),
    ("Ahmed", "Data Analyst"),
    ("Usman", "Developer")
]

groups = {}

for name, role in employees:
    groups.setdefault(role, []).append(name)

print(groups)

# ============================================

skills = ["Python", "SQL", "Python", "Pandas", "SQL", "Python"]

frequency = {}

for skill in skills:
    frequency[skill] = frequency.get(skill, 0) + 1

print(frequency)
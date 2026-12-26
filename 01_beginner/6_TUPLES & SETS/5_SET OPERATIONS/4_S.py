
# ==========================================
# TASK 11: DATA SCIENCE TEAM SKILLS ANALYZER
# Topic: Multiple Set Operations + Frozenset
# ==========================================

# Team skill sets
python_team = {"Python", "Pandas", "NumPy", "SQL"}

ml_team = {"Python", "Scikit-learn", "NumPy", "Statistics"}

data_analysts = {"SQL", "Excel", "Power BI", "Statistics"}

# Additional skill requirements
required_skills = {"Python", "SQL", "Statistics"}

optional_skills = {"Git", "Docker", "Excel"}


# 1. Find all unique skills across the three teams.
all_skills = python_team.union(ml_team, data_analysts)


# 2. Find skills shared by Python and ML teams.
shared_python_ml = python_team.intersection(ml_team)


# 3. Find skills exclusive to the Python team.
python_only = python_team.difference(ml_team)


# 4. Find skills belonging to either team, but not both.
unique_python_ml = python_team.symmetric_difference(ml_team)


# 5. Check whether all required skills are available.
requirements_met = required_skills.issubset(all_skills)


# 6. Check whether all_skills contains every optional skill.
optional_coverage = all_skills.issuperset(optional_skills)


# 7. Check whether ML and Data Analyst teams have no common skills.
teams_are_disjoint = ml_team.isdisjoint(data_analysts)


# 8. Convert all_skills into a frozenset.
fixed_skills = frozenset(all_skills)


# 9. Use frozenset as a dictionary key.
team_records = {
    fixed_skills: "Combined Data Science Team Skills"
}


# 10. Print every result.
print("All unique skills:", all_skills)
print("Shared Python and ML skills:", shared_python_ml)
print("Python-only skills:", python_only)
print("Unique Python and ML skills:", unique_python_ml)
print("Are all required skills available?", requirements_met)
print("Are all optional skills covered?", optional_coverage)
print("Are ML and Data Analyst teams disjoint?", teams_are_disjoint)
print("Fixed skills:", fixed_skills)
print("Team records:", team_records)


# ==========================================
# TASK 11: DATA SCIENCE TEAM PERFORMANCE ANALYZER
# Topic: Complete dictionary iteration challenge
# ==========================================

team_performance = {
    "Ali": {
        "role": "Data Analyst",
        "projects": 4,
        "skills": ["Python", "SQL", "Pandas"],
        "performance": 85
    },
    "Sara": {
        "role": "ML Engineer",
        "projects": 6,
        "skills": ["Python", "NumPy", "Scikit-learn"],
        "performance": 95
    },
    "Ahmed": {
        "role": "Data Engineer",
        "projects": 3,
        "skills": ["Python", "SQL", "Power BI"],
        "performance": 72
    },
    "Usman": {
        "role": "Data Scientist",
        "projects": 5,
        "skills": ["Python", "Pandas", "Statistics"],
        "performance": 90
    }
}

# Requirements:

# 1. Iterate through dictionary keys.
#    Print all employee names.

# 2. Iterate through dictionary values.
#    Print each employee's complete record.

# 3. Iterate through .items().
#    Display employee name, role, and performance.

# 4. Use enumerate(team_performance.items(), 1).
#    Display numbered employee records.

# 5. Sort employee names alphabetically.
#    Display their performance scores.

# 6. Find the employee with the highest performance.
#    Store the name and score.

# 7. Find employees with performance >= 85.
#    Store their records in high_performers.

# 8. Count all skills across the complete team.
#    Store the results in skill_counts.

# 9. Sort skill_counts by frequency.
#    Display the most frequently used skills first.

# 10. Calculate the team's average performance.
#     Display the final average.

# Expected final analysis:
# - Total employees: 4
# - Total projects: 18
# - Average performance: 85.5
# - Highest performer: Sara
# - High performers: 3

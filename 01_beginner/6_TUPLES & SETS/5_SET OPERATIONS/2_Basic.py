
# ==========================================
# TASK 9: USE FROZENSET AS A DICTIONARY KEY
# Topic: Hashability
# ==========================================

# 1. Create two frozensets.
python_sql = frozenset({"Python", "SQL"})
sql_excel = frozenset({"SQL", "Excel"})

# 2–3. Create a dictionary using frozensets as keys.
course_scores = {
    python_sql: 90,
    sql_excel: 85
}

# 4. Retrieve a score using a newly created frozenset.
retrieved_score = course_scores[frozenset({"SQL", "Python"})]

# 5. Print the retrieved score.
print("Retrieved score:", retrieved_score)

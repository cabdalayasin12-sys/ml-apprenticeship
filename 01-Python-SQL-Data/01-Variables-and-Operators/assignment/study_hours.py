"""Calculate how many hours I study each week."""

# Named variables explain what each number means. If the plan changes,
# only the value here needs to change, not the calculation below.
study_days = 6
hours_per_day = 4

# Python does the calculation, so the total always matches the values above.
total_hours = study_days * hours_per_day

# An f-string puts a variable inside text, so the output explains itself.
print(f"Weekly study hours: {total_hours}")

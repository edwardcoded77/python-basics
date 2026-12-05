"""Small examples of variables, strings, conditionals, and functions."""


name = "Python"
score = 85
print(f"Hello, {name}! Your score is {score}.")

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
else:
    grade = "Keep practicing"

print(f"Grade: {grade}")


def describe_grade(score):
    """Return a grade description for a score from 0 to 100."""
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    else:
        return "Keep practicing"


print(describe_grade(score))

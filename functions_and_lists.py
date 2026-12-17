"""Practice with functions and lists."""

def calculate_average(numbers):
    """Return the average of a non-empty list of numbers."""
    if not numbers:
        return None
    return sum(numbers) / len(numbers)


marks = [75, 82, 91, 68]
print("Marks:", marks)
print("First mark:", marks[0])

marks.append(88)
print("After adding a mark:", marks)
print("Average:", calculate_average(marks))

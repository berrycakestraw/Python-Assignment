#a
def average(marks):
    if not marks:
        return None
    return round(sum(marks)/len(marks), 1)

def grade(avg):
    if avg is None:
        return "N/A"
    if avg >= 80:
        return "A"
    elif avg >= 60:
        return "B"
    elif avg >= 50:
        return "C"
    elif avg >= 40:
        return "D"
    else:
        return "F"

#b
def report(name, marks):
    a=average(marks)
    g=grade(a)
    return f"{name:<8} {a if a is not None else 'N/A':<5} {g}"
def avg(positivi):
    sum = 0
    for v in positivi:
        sum += v
    return sum / len(positivi) if positivi else 0

voti = [30, 50, 60, 67, 83, 100]
positivi = [v for v in voti if v>=60]
print(positivi)
print(avg(positivi))
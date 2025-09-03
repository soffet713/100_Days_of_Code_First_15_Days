student_scores = [150, 142, 185, 120, 171, 184, 149, 24, 59, 68, 199, 78, 65, 89, 86, 55, 91, 64, 89]

total_exam_scores = sum(student_scores)
print(total_exam_scores)

scores_sum = 0
for score in student_scores:
    scores_sum += score

print(scores_sum)

max_score = 0
print(max(student_scores))

for score in student_scores:
    if score > max_score:
        max_score = score

print(max_score)

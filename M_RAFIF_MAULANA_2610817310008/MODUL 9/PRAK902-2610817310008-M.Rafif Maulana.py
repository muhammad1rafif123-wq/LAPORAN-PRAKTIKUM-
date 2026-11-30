scores = []
for x in input().split():
    scores.append(int(x))

scores.sort()
average = sum(scores) / len(scores)
print("Nilai urut :", scores)
print("Tertinggi :", max(scores))
print("Terendah :", min(scores))
print(f"Rata-rata : {average:.2f}")

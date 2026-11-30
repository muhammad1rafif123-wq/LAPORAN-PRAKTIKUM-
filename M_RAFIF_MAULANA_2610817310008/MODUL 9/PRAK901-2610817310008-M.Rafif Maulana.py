shopping = input().split(", ")
new_item = input()
bought = input()

shopping.append(new_item)
if bought in shopping:
    shopping.remove(bought)
else:
    print(bought, "tidak ada di daftar")

print("Daftar belanja :", shopping)
print("Jumlah barang :", len(shopping))

n = int(input())

stock = {}
for i in range(n):
    parts = input().split()
    stock[parts[0]] = int(parts[1])

m = int(input())

for i in range(m):
    parts = input().split()
    item = parts[0]
    sold = int(parts[1])
    if item not in stock:
        print(f"Barang {item} tidak ada")
    elif stock[item] < sold:
        print(f"Stok {item} tidak cukup")
    else:
        stock[item] -= sold
        print(f"Terjual {item} {sold}, sisa {stock[item]}")

print("Stok akhir :", stock)

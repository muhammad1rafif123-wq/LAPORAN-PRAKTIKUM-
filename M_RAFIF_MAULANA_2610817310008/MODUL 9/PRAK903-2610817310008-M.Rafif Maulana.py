n = int(input())

cities = []
for i in range(n):
    parts = input().split()
    city = (parts[0], float(parts[1]), float(parts[2]))
    cities.append(city)

for name, lat, lon in cities:
    print(f"{name} : lintang {lat}, bujur {lon}")

print("Tujuan pertama :", cities[0])

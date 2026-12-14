temps = [70, 80, 81, 90, 100]

for temp in temps:
    if temp > 80:
        print(temp, "fan on")
    else:
        print(temp, "fan off")   

temps.append(75)
print (temps)
print(len(temps))
temps.remove(100)
print(temps)
print(len(temps))

print("average", sum(temps) / len(temps))
print("highest", max(temps))
print("lowest", min(temps))
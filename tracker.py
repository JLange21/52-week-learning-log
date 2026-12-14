sensors = ["inlet temp", "outlet temp", "pressure", "level"]
readings = [70, 90, 45, 12]

for i in range(len(sensors)):
    print(sensors[i], readings[i])
tag = {
    "name": "TI-101",
    "value": 85,
    "units": "F",
    "alarm_high": 90
}

print(tag["name"], tag["value"], tag["units"])

if tag["value"] > tag["alarm_high"]:
    print("ALARM")
else:
    print("OK")

tags = [
    {"name": "TI-101", "value": 85, "units": "F", "alarm_high": 90},
    {"name": "PI-102", "value": 145, "units": "PSI", "alarm_high": 140},
    {"name": "FI-103", "value": 50, "units": "GPM", "alarm_high": 80},
]

for t in tags:
    if t["value"] > t["alarm_high"]:
        print(t["name"], t["value"], t["units"], "ALARM")
    else:
        print(t["name"], t["value"], t["units"], "OK")

tags[0]["value"] = 95
tags.append({"name": "LI-104", "value": 20, "units": "%", "alarm_high": 80})
for t in tags:
    print(t["name"], t["value"], t["units"])

alarm_count = 0

for t in tags:
    if t["value"] > t["alarm_high"]:
        alarm_count += 1

print("Active Alarms:", alarm_count)        
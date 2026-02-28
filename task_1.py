import math

input = '1h 45m,360s,25m,30m 120s,2h 60s'

times = input.split(",")
time_sum = 0

for time in times:
    time_part = time.split(" ")
    for part in time_part:
        if ("h" in part):
            time_sum += int(part.replace("h","")) * 60
        elif ("m" in part):
            time_sum += int(part.replace("m",""))
        elif ("s" in part):
            time_sum += math.floor(int(part.replace("s","")) / 60)

print(time_sum, "минут")
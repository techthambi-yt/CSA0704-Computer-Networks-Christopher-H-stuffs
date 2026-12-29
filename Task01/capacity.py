from math import ceil
active = ceil(40 * .70)
traffic = active * 3
print("Active desktops:", active)
print("Offered Mbps:", traffic)
print("Minimum Mbps:", round(traffic/.70, 2))
print("Shared Mbps per user:", round(100/active, 3))
for rate in (100, 1000):
    print(rate, "Mbps utilisation:", round(100*traffic/rate, 1), "%")
assert traffic == 84 and traffic/100 > .7 and traffic/1000 < .7
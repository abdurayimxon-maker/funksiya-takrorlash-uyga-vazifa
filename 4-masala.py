def tartibla_kalitlar(my_dict):
    saralangan = sorted(my_dict.items(), key=lambda x: x[1])

    return [kalit for kalit, _ in saralangan]

my_dict = {
    "t": 3,
    "p": 1,
    "y": 2,
    "o": 5,
    "h": 4,
    "n": 6,
}

natija = tartibla_kalitlar(my_dict)

for k in natija:
    print(k)
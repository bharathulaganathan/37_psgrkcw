import random
import collections

groups = [
    "Adadadadadadaaa..",
    "Moota Poochi",
    "Illa Nan solren",
    "Loopu",
    "Panda",
    "Wifi",
    "Avengers",
    "Sherubhai",
]

freq = collections.defaultdict(int)

for _ in range(100000):
    freq[random.choice(groups)] += 1

print(dict(freq))

# Cerca le righe che hanno una chiocciola in mezzo ad altri caratteri
import re
hand = open('mbox-short.txt')
for line in hand:
    line = line.rstrip()
    x = re.findall(r'\S+@\S+', line)
    if len(x) > 0:
        print(x)

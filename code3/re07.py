# Cerca le righe che hanno una chiocciola in mezzo ad altri caratteri
# I caratteri devono essere lettere o numeri
import re
hand = open('mbox-short.txt')
for line in hand:
    line = line.rstrip()
    x = re.findall(r'[a-zA-Z0-9]\S*@\S*[a-zA-Z]', line)
    if len(x) > 0:
        print(x)

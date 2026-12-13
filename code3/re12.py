# Cerca le righe che iniziano con 'Details: rev='
# seguito da numeri
# Poi stampa il numero se ne trova uno
import re
hand = open('mbox-short.txt')
for line in hand:
    line = line.rstrip()
    x = re.findall(r'^Details:.*rev=([0-9]+)$', line)
    if len(x) > 0:
        print(x)

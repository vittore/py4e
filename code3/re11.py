# Cerca le righe che iniziano con 'X', seguita da caratteri
# diversi dallo spazio bianco, poi da ':', da uno spazio
# e da un numero qualsiasi. Il numero può avere i decimali.
# Poi stampa il numero se ne trova uno
import re
hand = open('mbox-short.txt')
for line in hand:
    line = line.rstrip()
    x = re.findall(r'^X-.*: ([0-9.]+)', line)
    if len(x) > 0:
        print(x)

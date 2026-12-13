# Cerca le righe che iniziano con 'X', seguita da caratteri
# diversi dallo spazio bianco, poi da ':',
# da uno spazio e da un numero qualsiasi.
# Il numero può avere i decimali.
import re
hand = open('mbox-short.txt')
for line in hand:
    line = line.rstrip()
    if re.search(r'^X-.*: [0-9.]+', line):
        print(line)

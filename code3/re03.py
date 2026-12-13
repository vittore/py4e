# Cerca le righe che iniziano con 'F', seguita da
# 2 caratteri, seguiti da 'm:'
import re
hand = open('mbox-short.txt')
for line in hand:
    line = line.rstrip()
    if re.search('^F..m:', line):
        print(line)

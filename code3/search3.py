fhand = open('mbox-short.txt')
for line in fhand:
    line = line.rstrip()
    # Salta le righe 'non interessanti'
    if not line.startswith('From:'):
        continue
    # Elabora la riga 'interessante'
    print(line)

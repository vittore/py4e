import os
import urllib.request, urllib.parse, urllib.error

print('Inserisci un URL come http://data.pr4e.org/cover3.jpg')
urlstr = input().strip()
img = urllib.request.urlopen(urlstr)

# Prendi l'ultima "parola"
words = urlstr.split('/')
fname = words[-1]

# Non sovrascrivere il file
if os.path.exists(fname):
    if input('Sostituire ' + fname + ' (S/n)?') != 'S':
        print('Dati non copiati')
        exit()
    print('Sostituzione di', fname)

fhand = open(fname, 'wb')
size = 0
while True:
    info = img.read(100000)
    if len(info) < 1: break
    size = size + len(info)
    fhand.write(info)

print(size, 'caratteri copiati in', fname)
fhand.close()

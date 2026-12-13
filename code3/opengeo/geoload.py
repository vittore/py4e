import urllib.request, urllib.parse, urllib.error
import http
import sqlite3
import json
import time
import ssl
import sys

# https://py4e-data.dr-chuck.net/opengeo?q=Ann+Arbor%2C+MI
serviceurl = 'https://py4e-data.dr-chuck.net/opengeo?'

# Dettagli aggiuntivi per urllib
# http.client.HTTPConnection.debuglevel = 1

conn = sqlite3.connect('opengeo.sqlite')
cur = conn.cursor()

cur.execute('''
CREATE TABLE IF NOT EXISTS Locations (address TEXT, geodata TEXT)''')

# Ignora gli errori dei certificati SSL
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

fh = open("where.data")
count = 0
nofound = 0
for line in fh:
    if count > 100 :
        print('Recuperate 100 località, esegui di nuovo per recuperarne altre')
        break

    address = line.strip()
    print('')
    cur.execute("SELECT geodata FROM Locations WHERE address= ?",
        (memoryview(address.encode()), ))

    try:
        data = cur.fetchone()[0]
        print("Già nel database", address)
        continue
    except:
        pass

    parms = dict()
    parms['q'] = address

    url = serviceurl + urllib.parse.urlencode(parms)

    print('Recupero di', url)
    uh = urllib.request.urlopen(url, context=ctx)
    data = uh.read().decode()
    print('Recuperati', len(data), 'caratteri', data[:20].replace('\n', ' '))
    count = count + 1

    try:
        js = json.loads(data)
    except:
        print(data)  # Stampa i dati, nel caso che unicode causi un errore
        continue

    if not js or 'features' not in js:
        print('==== Errore nel download ====')
        print(data)
        break

    if len(js['features']) == 0:
        print('==== Oggetto non trovato ====')
        nofound = nofound + 1

    cur.execute('''INSERT INTO Locations (address, geodata)
        VALUES ( ?, ? )''',
        (memoryview(address.encode()), memoryview(data.encode()) ) )

    conn.commit()

    if count % 10 == 0 :
        print('Pausa per un momento...')
        time.sleep(5)

if nofound > 0:
    print('Numero di località non trovate:', nofound)

print("Esegui geodump.py per leggere i dati dal database e visualizzarli su una mappa.")


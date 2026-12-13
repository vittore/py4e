# Per eseguire questo programma, scarica il file zip di BeautifulSoup
# http://www.py4e.com/code3/bs4.zip
# e decomprimilo nella stessa directory di questo file,
# oppure usa pip install beautifulsoup4 per avere l'ultima versione

import urllib.request, urllib.parse, urllib.error
from bs4 import BeautifulSoup
import ssl # di norma verifica i certificati, con il protocollo più sicuro (TLS)

# Ignora gli errori dei certificati SSL/TLS
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

url = input('Indirizzo: ')
html = urllib.request.urlopen(url, context=ctx).read()
soup = BeautifulSoup(html, 'html.parser')

# Recupera tutti i tag a
tags = soup('a')
for tag in tags:
    print(tag.get('href', None))

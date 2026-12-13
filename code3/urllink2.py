# Per eseguire questo programma, scarica il file zip di BeautifulSoup
# http://www.py4e.com/code3/bs4.zip
# e decomprimilo nella stessa directory di questo file

from urllib.request import urlopen
from bs4 import BeautifulSoup
import ssl

# Ignora gli errori dei certificati SSL
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

url = input('Indirizzo: ')
html = urlopen(url, context=ctx).read()
soup = BeautifulSoup(html, "html.parser")

# Recupera tutti i tag a
tags = soup('a')
for tag in tags:
    # Guarda le parti di un tag
    print('TAG:', tag)
    print('URL:', tag.get('href', None))
    print('Contenuto:', tag.contents[0])
    print('Attributi:', tag.attrs)

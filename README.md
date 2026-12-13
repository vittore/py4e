# pythonlearn

Sito Web temporaneo per www.pythonlearn.com

La versione Python3 degli script è nella cartella code3

Se siete interessati al libro Python for Everybody date un'occhiata alle cartelle

* book
* figures
* images

per lo stato di avanzamento della traduzione.

per ospitarci

    cp config-dist.php config.php 

E modificate le variabili secondo le vostre necessità

Le impostazioni pubbliche (nome del sito, lezioni, menu) stanno in `tsugi_settings.php`, incluso alla fine di `tsugi/config.php`. Le password restano in `tsugi/config.php`.

Il menu in alto è costruito da `buildmenu.php` tramite `$CFG->top_menu_callback`. `tsugi.php` è il front controller (`/lessons`, `/login`, `/assignments`, ...). `nav.php` chiama solo `$OUTPUT->topNav()`.

Fate riferimento al file `book/README.md` per ulteriori dettagli.

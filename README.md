# Els deures de Maria

Web d'exercicis per a repassar. Funciona en mòbil, ordinador i iPad antics (només HTML i CSS, sense JavaScript).
Cada pàgina té un botó per a canviar entre valencià i castellà (CSS pur).

- `index.html`: portada amb les assignatures de 3r de Primària.
- `3-primaria/llengua.html`: valencià (`generador/valencia.py`).
- `3-primaria/matematiques.html`: aproximar, sumes i restes, diners (`generador/matematiques.py`).
- `3-primaria/medi.html`: les plantes (`generador/medi.py`).
- `generador/comu.py`: format de preguntes, estils, botó d'idioma (`T(valencià, castellà)`) i plantilla de pàgina.

Per a regenerar: `python3 generador/<fitxer>.py`. Per a una assignatura nova, crea un generador que use `comu.pagina(...)` i afegeix la targeta a `index.html`.

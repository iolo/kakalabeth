#!/bin/bash
set -x
set -e
DSK_FILE=kakalabeth.dsk
python3 utf8_to_3327.py kaka6.utf8.txt kaka6.3327.txt
python3 tokenize.py kaka6.3327.txt kaka6.bas
a2kit delete -d ${DSK_FILE} -f kaka6
cat kaka6.bas | a2kit put -d ${DSK_FILE} -f kaka6 -t atok -a 8192

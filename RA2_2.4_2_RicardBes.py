# Administració de Sistemes Informàtics en Xarxa
# 
# Autor: Ricard Bes Guimerà
# Data: 29/11/2026
# Versió: 1
#
# Descripció: Demana una frase i compta quantes vocals conté.
# Especificacions Programa que una frase compti les vocals que conté.

frase = input("Introdueix una frase: ")

vocals = "aeiouAEIOU"

comptador = 0

for lletra in frase:
    if lletra in vocals:
        comptador += 1

print("La frase conté", comptador, "vocal(s).")

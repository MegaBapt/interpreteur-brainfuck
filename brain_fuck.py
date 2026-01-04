from os.path import exists
import sys
code = []
lecteur = 0
binaire = []
curseur = 0
memoire = 1

if __name__ == "__main__":
	if (len(sys.argv) <= 1):
		print("Vous devez indiquer le nom du fichier brain fuck à analyser.")
		print("Exemple : brain_fuck.py code")
		quit()
	else:
		try:
			fileName = sys.argv[1]
			nombre = 1
			if (exists(fileName)):
				file = open(fileName, "r")
				fichier = file.read()
				for caractere in fichier:
					code.append(caractere)

				print(f"Init du compilateur avec le fichier {fileName}")
			else:
				print(f"Le fichier {fileName} n'existe pas")
		except Exception:
			print("Erreur lors de l'init de l'interpréteur.")
		finally:
			if (file != None):
				file.close()


	while lecteur != len(code):
		while curseur > len(binaire)-2:
			binaire.append(0)
		if code[lecteur] == "+":
			binaire[curseur] += 1

		elif code[lecteur] == "-":
			binaire[curseur] -= 1

		elif code[lecteur] == ">":
			curseur += 1

		elif code[lecteur] == "<":
			if curseur != 0:
				curseur -= 1

		elif code[lecteur] == "[":
			memoire == 1
			if binaire[curseur] == 0:
				while memoire != -1:
					lecteur += 1
					if code[lecteur] == "[":
						memoire += 1
					if code[lecteur] == "]" and memoire != 0:
						memoire -= 1
					if code[lecteur] == "]" and memoire == 0:
						break 

		elif code[lecteur] == "]":
			memoire = 1
			if binaire[curseur] != 0:
				while memoire != -1:
					lecteur -= 1
					if code[lecteur] == "]":
						memoire += 1
					if code[lecteur] == "[" and memoire != 0:
						memoire -= 1
					if code[lecteur] == "[" and memoire == 0:
						break

		elif code[lecteur] == ".":
			# j'ai ajouté ", end=''", ca permet de supprimer le retour charriot dans le print
			# Comme cela, le Hello World! est sur une seule ligne. :-)
			print(chr(binaire[curseur]), end='')

		elif code[lecteur] == ":":
			# j'ai ajouté ", end=''", ca permet de supprimer le retour charriot dans le print
			# Comme cela, le Hello World! est sur une seule ligne. :-)
			print(binaire[curseur], end='')

		elif code[lecteur] == ",":
			binaire[curseur] = ord(input("\n"))
			

		elif code[lecteur] == ";":
			binaire[curseur] = int(input("\n"))

		else:
			pass
			
		lecteur += 1
#	for index, nombre in enumerate(binaire, start = 1):
#		print(f"le nombre numero {index} est {nombre}") 
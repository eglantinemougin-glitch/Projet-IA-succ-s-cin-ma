# reformatage base de donnée 
import csv

base_init = {}
# code d'Eglantine !!!
csv_file = 'nom_fichier'
liste_dicos = []
with open(csv_file, encoding='utf-8-sig') as csvfile:
    reader = csv.DictReader(csvfile, delimiter=';')
    for row in reader:
        liste_dicos.append(dict(row))
base_finale ={}

modèle = csv.reader(open('movie_statistic_dataset_modif.csv', mode='r', newline='', encoding='utf-8', errors="ignore"),delimiter=",")
copie = csv.writer(open('movie_statistic_dataset_modif.csv', mode='w', newline='', encoding='utf-8',errors="ignore"),delimiter=",")

Première_ligne = next(modèle)
Toutes_lignes = []
Toutes_lignes.append(Première_ligne)
print(Toutes_lignes)

ligne_vide = [None for i in range (len(Première_ligne))]


#for ligne in Toutes_lignes :
#   copie.writerow(ligne)
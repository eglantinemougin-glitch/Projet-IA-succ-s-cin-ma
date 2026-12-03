# reformatage base de donnée 
import csv

base_init = {}
liste_dicos = []
with open('movie_statistic_dataset.csv', encoding='utf-8-sig') as csvfile:
    reader = csv.DictReader(csvfile, delimiter=';')
    for row in reader:
        liste_dicos.append(dict(row))
base_finale ={}

x= 0
for key in liste_dicos[0].keys():
    x += 1

#print(liste_dicos[50])
copie = csv.writer(open('movie_statistic_dataset_modif.csv', mode='w', newline='', encoding='utf-8',errors="ignore"),delimiter=",")

for l in range (len(liste_dicos)):
    ligne_vide = [None for i in range (x)]
    i = 0
    for key in liste_dicos[l].keys():
        ligne_vide[i] == liste_dicos[l][key]
        i+= 1
    


#for ligne in Toutes_lignes :
#   copie.writerow(ligne)
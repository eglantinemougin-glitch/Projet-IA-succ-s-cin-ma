# reformatage base de donnée 
import csv

base_init = {}
liste_ligne = []

copie = csv.writer(open('movie_statistic_dataset_modif.csv', mode='w', newline='', encoding='utf-8',errors="ignore"),delimiter=";")

with open('movie_statistic_dataset.csv', encoding='utf-8-sig') as csvfile:
    reader = csv.reader(csvfile, delimiter=';')
    for row in reader:
        liste_ligne.append(row)
        print(row)
        if len(liste_ligne) > 1 :
            if '/' not in row[1]:
                l = 0
                titre = ''
                while '/' not in row[1+l]:
                    l+=1
                for i in range (1+l):
                    titre += row[i]
                print(titre)
                for i in range (l) :
                    row.pop(i+1)
                row[0] = titre
                copie.writerow(row)
            else :
                copie.writerow(row)
        else :
            copie.writerow(row)
base_finale ={}
print(liste_ligne[1])

    
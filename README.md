# Projet-IA-succes-cinema

Lien vers la base de donnée : https://www.kaggle.com/datasets/alessandrolobello/the-ultimate-film-statistics-dataset-for-ml

Si toutes les informations sont dans le première colonne du fichier lors de l'ouverture.
Dans le fichier csv :
* Aller dans **Données**
* **Selectionner la première colonne**
* Aller dans **Outils de données**
* **Convertir** 
    * Selectionné **Délimité**
    * Suivant
    * Dans **séparateurs** choisissez **Virgule**
    * Suivant
    * Terminer

Les colonnes devrais être remplis "jusqu'à" la colonne N

**PS** : Certainne colonnes présentes des information au delà de cette colonne. Cela est du au fait que certain titre de film contiennent des virgules.
Pour réglé cela :
* Soit décaler et concaténé les titres de films manuellement (il y en a 43 a faire)
* Soit utiliser un code (pas encore fonctionnel)
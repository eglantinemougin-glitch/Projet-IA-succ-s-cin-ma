#from sklearn import linear_model 
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression
import numpy as np
from data.Code_Recup_Donnee_Projet_IA import recup_info # appel de la fonction recup_info du fichier 

dico_données = recup_info() #dictionnaire contenant les données
#print(dico_données)

Features = np.array([dico_données['Durée'], dico_données['Budget'], dico_données['Date de naissance'],
                     dico_données['Date de production jour']]).T
Target = np.array(dico_données['Gain mondial'])

dico = {"Titre" : 0,                   #A 
        "Date de production jour" : 1, #B
        "Genre" : 2,                   #C
        "Durée" : 3,                   #D
        "Directeur" : 4,               #E
        "Date de naissance" : 6,       #G
        "Budget" : 11,                 #L
        "Gain domestic" : 12,          #M
        "Gain mondial" : 13            #N
        }


#print("Forme de Features :", Features.shape)
#print("Forme de Target :", Target.shape)

def create_model():
    return make_pipeline(
        StandardScaler(),
        LinearRegression() ) 


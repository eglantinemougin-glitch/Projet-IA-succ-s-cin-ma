from model import create_model, FEATURES, TARGET 
from sklearn.model_selection import train_test_split
import pandas as pd

def train_model():
    # Récupération des données
    df = pd.read_csv('../movie_statistic_dataset_modif.csv', on_bad_lines = 'skip') # pour le moment le programme ne vas pas plus loin que sa
    X = df[FEATURES]
    y = df[TARGET]
    
    # Séparer entraînement et test
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=43)
    print("Entraînement :", X_train.shape[0], "valeurs")
    print("Test :", X_test.shape[0], "valeurs")

    # Créer et entraîner le modèle
    model = create_model()
    model.fit(X_train, y_train)
    # Sauvegarder le modèle et le jeu de test

train_model()
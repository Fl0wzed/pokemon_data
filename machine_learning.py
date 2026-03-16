import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, classification_report

#.Tester et comparer les differentes familles de modele de ML
# Famille : 
# - Arbre de decision -> Random Forest, Decision Tree
# - Distance -> KNN
# - Réseau de neurones
# - Modeles linéaires

df = pd.read_csv("data/Pokemon.csv")

#1. Preparation des donnees
X = df[['HP', 'Attack', 'Defense', 'Sp. Atk', 'Sp. Def', 'Speed', 'Total']]
y = df['Legendary']

#Nombre de legendaires
nb_leg = y.value_counts()
print(nb_leg)

#2. Split et scaling
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42
)

#. Scaling pour le modele KNN
scaler = StandardScaler()
scaler.fit(X_train)

X_train_scaled = scaler.transform(X_train)
X_test_scaled = scaler.transform(X_test)

#3. Entrainer les modeles

# Boucle pour entrainer differents modeles plus simplement au lieu de faire individuellement
models = {
    "Random Forest": (RandomForestClassifier(n_estimators=100, random_state=42), X_train, X_test),
    "Knn": (KNeighborsClassifier(n_neighbors=5), X_train_scaled, X_test_scaled),
    "Decision Tree": (DecisionTreeClassifier(random_state=42), X_train, X_test)
}

for name, (model, X_tr, X_te) in models.items() :
    model.fit(X_tr, y_train)
    y_pred = model.predict(X_te)

    print(f"\n{name} : {accuracy_score(y_test, y_pred):.2%}")

    if name == "Random Forest" :
        print(classification_report(y_test, y_pred))

#5. Trouver quelle stat est la plus utile pour detecter un legendaire

print("\nImportance des stats pour determiner un legendaire")

noms = X.columns
#Ici je récupère directement dans le dictionnaire le RandomForestClassifier
valeurs = models['Random Forest'][0].feature_importances_

noms_valeur_tries = sorted(zip(noms, valeurs), key=lambda x : x[1], reverse=True)

for nom, valeur in noms_valeur_tries :
    print(f"{nom} : {valeur:.2%}")
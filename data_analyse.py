import os
import pandas as pd
import matplotlib.pyplot as plt

#pour les personnes qui ont lance le projet grace a docker, j'ai mis les graphiques dans le dossier graphique
#car vous ne pouvez pas visualiser les graphiques dans un conteneur
os.makedirs("graphique", exist_ok=True) #cree le dossier graphique si il n'existe pas encore

df = pd.read_csv("data/Pokemon.csv")

#1. Nombre de ligne et colonnes, et 3 premieres lignes du dataframe
print(df.shape)
print(df.head(3))

#2. Nombre de pokemon de type "Water"
df_water = df[df["Type 1"] == "Water"]
print(len(df_water))

#3. Stats des pokemon de type "Water"
print(df_water.describe())

#4. Seulement les moyennes des stats des pokemon
print(df_water.describe().loc["mean"])

#5. Histogramme des HP des pokemon de generation 3
df_gen3 = df[df["Generation"] == 3]
print(len(df_gen3))
plt.hist(df_gen3["HP"], bins=15) #regroupe les pokemon de gen3 en 15 groupes(bins) en fonction de leur nombre d'hp
plt.title("HP des pokemon de generation 3")
plt.xlabel("HP")
plt.ylabel("Nombre de pokemon")
plt.tight_layout()
plt.savefig("graphique/histgen3.png") #enregistre le graphique dans le dossier
plt.show()
plt.close()

#6. Bar chart des defence moyenne de tous les pokemon dans l'ordre croissant en fonction de leur type 1
defence_by_type1 = df.groupby("Type 1")["Defense"].mean().sort_values()
plt.bar(defence_by_type1.index, defence_by_type1.values) #graphique pour comparer les moyennes de chaque type 1
plt.title("Defence moyenne par type 1")
plt.xlabel("Type")
plt.xticks(range(len(defence_by_type1)), defence_by_type1.index, rotation=45)
plt.ylabel("Defense")
plt.tight_layout()
plt.savefig("graphique/barcharttype1.png")
plt.show()
plt.close()

#7. Nombre de pokemon legendaire et leur stat moyennes
df_legendaire = df[df["Legendary"] == True]
print("Nombre de legendaire :", len(df_legendaire))
stats = ["HP", "Attack", "Defense", "Sp. Atk", "Sp. Def", "Speed"]
print(df_legendaire[stats].describe().loc["mean"])

#8. Heatmap des pokemons legendaires
corr_leg = df_legendaire[stats].corr()
plt.imshow(corr_leg, cmap="coolwarm") #attend un matrice de correlation donc bien faire un corr avant
plt.title("Correlation des stats des pokemon legendaires")
plt.xticks(range(len(stats)), stats, rotation=45)
plt.yticks(range(len(stats)), stats)
plt.colorbar()
plt.tight_layout()
plt.savefig("graphique/heatmapleg.png")
plt.show()
plt.close()
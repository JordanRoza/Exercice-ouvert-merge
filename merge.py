print("\n", "-" * 20)

import pandas as pd

college = pd.read_csv("data/ips-colleges-rhone.csv")
annuaire = pd.read_csv("data/annuaire-rhone.csv")
population = pd.read_csv("data/population-communes-2023.csv")
lyces = pd.read_csv("data/ips-lycees-rhone.csv")
print(
    f"Lignes des fichiers (collèges, annuaire, populations, lycées) : {len(college)} {len(annuaire)} {len(population)} {len(lyces)}"
)
# conserve uniquement les colonnes utilisées
college = college[["uai", "nom_de_l_etablissement", "code_insee_de_la_commune", "ips"]]
# premiere fusion entre college et annuaire sans les doublons de annuaire
annuaire = annuaire.drop_duplicates(subset=["identifiant_de_l_etablissement"])
gp1 = pd.merge(
    college,
    annuaire,
    left_on="uai",
    right_on="identifiant_de_l_etablissement",
    how="left",
)
# deuxième fusion en ajoutant la population pour avoir le nb d'habitants de la commune
gp2 = pd.merge(gp1, population, on="code_commune")
# troisième fusion en ajoutant le nombre de lyces sur la commune
nb_lyces = lyces["code_insee_de_la_commune"].value_counts().rename("nb_lycees")
gp3 = pd.merge(
    gp2,
    nb_lyces,
    left_on="code_commune",
    right_on="code_insee_de_la_commune",
    how="left",
)
print(f"Lignes après chaque merge : {len(gp1)} {len(gp2)} {len(gp3)}")
# conserve uniquement les colonnes utiles
table_groupee = gp3[
    [
        "uai",
        "nom_de_l_etablissement",
        "code_insee_de_la_commune",
        "ips",
        "appartenance_education_prioritaire",
        "population",
        "nb_lycees",
    ]
]
# remplace les Nan de la colonne nb_lyces par 0
table_groupee["nb_lycees"] = table_groupee["nb_lycees"].fillna(0).astype(int)
print(f"Taille de colleges : {table_groupee.shape}")
print(
    "Aperçu de colleges :\n",
    table_groupee[
        ["uai", "ips", "appartenance_education_prioritaire", "population", "nb_lycees"]
    ]
    .head(5)
    .to_string(index=False),
)

# Nombre de collèges hors éducation prioritaire
college_norep = table_groupee["appartenance_education_prioritaire"].isna()
# Nombre de collèges sans lycés
college_ss_lycee = table_groupee["nb_lycees"] == 0
# Nombre de collèges dans commune de moins de 10 000 habitants
college_moins10k = table_groupee["population"] <= 10000
# l'IPS moyen, arrondi à 0.1 des collèges REP+
ips_moy_rep_plus = (
    table_groupee[table_groupee["appartenance_education_prioritaire"] == "REP+"]["ips"]
    .mean()
    .round(1)
)
# l'IPS moyen, arrondi à 0.1 des collèges sans lycée dans leur commune
ips_moy_ss_lycee = table_groupee[college_ss_lycee]["ips"].mean().round(1)
# l'IPS moyen, arrondi à 0.1 des collèges d'une commune de moins de 10 000 habitants
ips_moy_moins10k = table_groupee[college_moins10k]["ips"].mean().round(1)
print(
    f"Collèges hors éducation prioritaire / sans lycée dans la commune / commune de moins de 10 000 habitants : {college_norep.sum()} {college_ss_lycee.sum()} {college_moins10k.sum()}"
)
print(
    f"IPS moyen des collèges REP+ / sans lycée dans la commune / commune de moins de 10 000 habitants : {ips_moy_rep_plus} {ips_moy_ss_lycee} {ips_moy_moins10k}"
)

# print("\ncollege\n", college.iloc[0])  # uai /
# print("\nannuaire\n", annuaire.iloc[0])  #  / identifiant_de_l_etablissement / code_commune
# print("\npopulation\n", population.iloc[0])  # / code_commune
# print("\nlyces\n", lyces.iloc[0])  # /code_insee_de_la_commune

# print(annuaire["identifiant_de_l_etablissement"].value_counts().sort_values(ascending=False))

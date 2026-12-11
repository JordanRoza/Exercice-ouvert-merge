import pandas as pd

print("\n", "-" * 20)
college = pd.read_csv("data/ips-colleges-rhone.csv")
annuaire = pd.read_csv("data/annuaire-rhone.csv")
population = pd.read_csv("data/population-communes-2023.csv")
lyces = pd.read_csv("data/ips-lycees-rhone.csv")
print(len(college), len(annuaire), len(population), len(lyces))

# retire les doublons de annuaire
annuaire = annuaire.drop_duplicates(subset=["identifiant_de_l_etablissement"])
gp1 = pd.merge(
    college,
    annuaire,
    left_on="uai",
    right_on="identifiant_de_l_etablissement",
    how="left",
)

print(gp1.shape)


# print("\ncollege\n", college.iloc[0])  # uai /
# print("\nannuaire\n", annuaire.iloc[0])  #  / identifiant_de_l_etablissement / code_commune
# print("\npopulation\n", population.iloc[0])  # / code_commune
# print("\nlyces\n", lyces.iloc[0])  # /code_insee_de_la_commune

# print(annuaire["identifiant_de_l_etablissement"].value_counts().sort_values(ascending=False))

# Projet IPS
```
Ce programme affiche une anamyse des collèges du Rhône.
ips / appartenance_education_prioritaire / population commune / nombre de lycees dans la commune
```
## Les données	
```
ips-colleges-rhone.csv : IPS des 173 collèges du Rhône, rentrée 2024-2025
annuaire-rhone.csv : annuaire de l'éducation du Rhône, une ligne par site d'un établissement
population-communes-2023.csv : population des 4 033 communes d'Auvergne-Rhône-Alpes au 1er janvier 2023
ips-lycees-rhone.csv : IPS des 115 lycées du Rhône, rentrée 2024-2025

Sources:
annuaire de l'éducation, indice de position sociale des collèges et des lycées (data.education.gouv.fr, Licence Ouverte 2.0) 
établissements du Rhône, populations de référence 2023 des communes d'Auvergne-Rhône-Alpes (Insee) 
Les 4 fichiers sont a copier dans le dossier data
```
## Installer	
```
PS C:\Users\Utilisateur> cd ../..
PS C:\> cd .\da\
PS C:\da> .\.venv\Scripts\activate
(da) PS C:\da> cd .\weeks\week_06\Exercice-ouvert-merge
(da) PS C:\da\weeks\week_06\Exercice-ouvert-merge> uv run python .\merge.py

```
## Lancer	
```
la commande: (da) PS C:\da\weeks\week_06\Exercice-ouvert-merge> uv run python .\merge.py
la sortie qu'on doit obtenir: 
- le nombre de lignes de chaque fichier
- le nombre de lignes après chaque fusion
- la taille de la table de sorite
- un  tabmleai des 5 premieres lignes
- Le nombre de collèges hors éducation prioritaire / sans lycée dans la commune / commune de moins de 10 000 habitants
- Les IPS moyen des collèges REP+ / sans lycée dans la commune / commune de moins de 10 000 habitants
```
## Résultats
### Préparation et fusion des données

* **Lignes des fichiers initiaux :**
  * Collèges : `173`
  * Annuaire : `1 553`
  * Populations : `4 033`
  * Lycées : `115`
* **Lignes après chaque merge :** `173` → `173` → `173`
* **Taille finale du DataFrame `colleges` :** `(173, 7)`

### Aperçu de `colleges`

| uai | ips | appartenance_education_prioritaire | population | nb_lycees |
| :--- | :---: | :---: | :---: | :---: |
| **0690002C** | 122.0 | `NaN` | 8 206 | 0 |
| **0690005F** | 102.6 | `NaN` | 2 082 | 0 |
| **0690016T** | 97.7 | `NaN` | 4 306 | 0 |
| **0690060R** | 85.7 | REP | 85 943 | 11 |
| **0690080M** | 114.2 | `NaN` | 4 677 | 0 |

### Indicateurs clés

* **Nombre de collèges :**
  * Hors éducation prioritaire : **140**
  * Sans lycée dans la commune : **51**
  * Commune de moins de 10 000 habitants : **49**

* **IPS moyen :**
  * Collèges REP+ : **76.3**
  * Sans lycée dans la commune : **117.2**
  * Commune de moins de 10 000 habitants : **118.8**

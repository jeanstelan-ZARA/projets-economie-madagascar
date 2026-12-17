  ## Projet PIB par habitant : Madagascar comparé à 3 pays africains (1990-2025)

### Question
Comment le PIB par habitant de Madagascar a-t-il évolué depuis 1990, et comment se compare-t-il au Mozambique, à la Tanzanie et au Burkina Faso ?

### Méthode
- Données : PIB par habitant en dollars internationaux (parité de pouvoir d'achat), Banque mondiale via Our World in Data.
- Analyse en Python (pandas, matplotlib) : valeurs de 1990, 2000, 2010 et 2025 pour Madagascar, variation en % entre 1990 et 2025 pour les 4 pays, courbes comparées.

### Résultats
| Pays | Variation 1990-2025 |
|---|---|
| Mozambique | +165,0 % |
| Burkina Faso | +136,9 % |
| Tanzanie | +112,9 % |
| Madagascar | -15,2 % |

- Madagascar : environ 1 970 en 1990, environ 1 700 en 2000, environ 1 635 en 2010, environ 1 670 en 2025.
- En moyenne, la production par habitant de Madagascar a baissé de 15 % entre 1990 et 2025.
- Les trois autres pays produisent en moyenne plus par habitant en 2025 qu'en 1990.

### Nuance : le niveau de départ
Les quatre pays ne partaient pas du même niveau en 1990 : Madagascar environ 1 970, Tanzanie environ 1 800, Burkina Faso environ 1 100, Mozambique environ 550. Un pays qui part de très bas peut afficher une forte hausse en %. En 2025, Madagascar reste au-dessus du Mozambique (environ 1 670 contre 1 450), mais loin derrière le Burkina Faso (environ 2 630) et la Tanzanie (environ 3 820).

### Hypothèse (à vérifier)
Les deux chutes visibles de Madagascar en 2002 et en 2009 correspondent à des crises politiques. Elles ont pu freiner la croissance. Ce graphique ne le prouve pas.

### Limites des données
- Seulement 4 pays comparés (choisis par moi) : ils ne permettent pas de classer Madagascar parmi tous les pays d'Afrique.
- Le PIB par habitant est une moyenne : il ne dit rien de la répartition des richesses entre les habitants.
- Les dernières années peuvent être des estimations.
- Le fichier contient des regroupements (« World », régions) qui ne sont pas des pays : ils sont exclus des comparaisons.

### Fichiers
- `projet_3_pib.py` : le script
- `gdp-per-capita-worldbank.csv` : les données
- `Courbes_pib_per_capita_comparaison.png` : le graphique

Source : [Our World in Data, PIB par habitant (Banque mondiale)](https://ourworldindata.org/grapher/gdp-per-capita-worldbank), licence CC BY 4.0.

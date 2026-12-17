
import pandas as pd
import matplotlib.pyplot as plt

FICHIER = "DONNEE_INFLATION_COMPLET.csv"
COLONNE_ORIGINE = "Inflation, consumer prices (annual %)"

def charger_madagascar(fichier):
    tableau = pd.read_csv(fichier)
    madagascar = tableau[tableau["Code"] == "MDG"].copy()
    madagascar = madagascar.rename(columns={COLONNE_ORIGINE: "Inflation"})
    return madagascar.sort_values("Year")

def moyennes_par_decennie(madagascar):
    #madagascar["decennie"] = 10 * (madagascar["Year"] // 10)
    return madagascar.groupby(10 * (madagascar["Year"] // 10))["Inflation"].mean()

def valeur_apres_inflation(madagascar, annee_debut, annee_fin, montant):
    periode = madagascar[(madagascar["Year"] >annee_debut) & (madagascar["Year"] <=annee_fin)]
    coefficients=1+(periode['Inflation']/100)
    produit_coefficients=coefficients.prod()
    perte = (1 - 1 / produit_coefficients) * 100
    valeur_obtenue=(produit_coefficients*montant).round(0)
    return valeur_obtenue, perte

def tracer_courbe(madagascar, depuis):
    tableau_filtre=madagascar[madagascar['Year']>=depuis]
    courbe_inflation=tableau_filtre[['Year','Inflation']]
    courbe_inflation.plot(x='Year', y='Inflation')
    plt.title(f"Inflation depuis {depuis}")
    plt.ylabel("%")
    plt.xlabel("Annee")
    plt.tight_layout()
    plt.savefig(f"courbe_{depuis}.png")
    plt.show()

def annees_remarquable(pays,madagascar):
    annees_min = madagascar.loc[madagascar['Inflation'].idxmin()]
    annees_pic = madagascar.loc[madagascar["Inflation"].idxmax()]
    return f"l'année {annees_pic['Year']} {pays} a connu un taux inflationniste le plus élevé environ {annees_pic['Inflation'].round(2)} %\n et le taux inflationniste le plus faible estimé de {annees_min['Inflation'].round(2)} % en {annees_min['Year']}"

def titre(texte):
    print("\n" + "=" * 50)
    print(texte)
    print("=" * 50)

def formater_montant(montant):
    return f"{montant:,.0f}".replace(",", " ")


# --- PROGRAMME PRINCIPAL ---
madagascar = charger_madagascar(FICHIER)

titre("1. Inflation moyenne par décennie (en %)")
print(moyennes_par_decennie(madagascar).round(1).to_string())

titre("2. Pic et déflation")
print(annees_remarquable('Madagascar',madagascar))

montant_annee_debut=100000
annee_debut=2019
annee_fin=2023
titre(f"3. Effet de l'inflation sur un budget de {formater_montant(montant_annee_debut)} Ar ({annee_debut} -> {annee_fin})")
valeur, perte = valeur_apres_inflation(madagascar, annee_debut, annee_fin, montant_annee_debut)
print(f"{formater_montant(montant_annee_debut)} Ar de {annee_debut} équivalent à environ {formater_montant(valeur)} Ar de {annee_fin} ; un budget resté à {formater_montant(montant_annee_debut)} Ar a perdu environ {perte:.1f} % de son pouvoir d'achat.")
# 100 000 Ar de 2019 équivalent à environ 131 000 Ar de 2023 ; un budget resté à 100 000 Ar a perdu environ 24 '%' de son pouvoir d'achat."
tracer_courbe(madagascar, 1990)

# print('des années sans valeurs: ',madagascar["Inflation"].isna().sum())

# La décennie la plus inflationniste est 1980 (18,56 %) et la moins inflationniste est 1960 (moyenne 2,60 %).
# L'année du pic est 1995 (49,08 %), et la seule année de déflation est 2003 (-1,70 %).
# 100 000 Ar de 2019 équivalent à environ 131 000 Ar de 2023 ; un budget resté à 100 000 Ar a perdu environ 24 % de son pouvoir d'achat.

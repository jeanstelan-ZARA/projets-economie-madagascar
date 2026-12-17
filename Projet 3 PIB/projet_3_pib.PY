import pandas as pd
import matplotlib.pyplot as plt

FICHIER="gdp-per-capita-worldbank.csv"
CODE_PAYS=['MOZ','TZA','BFA','MDG']

def lire_fichier(fichier):
    donnee=pd.read_csv(fichier)
    donnee=donnee.rename(columns={'GDP per capita':'pib','World region according to OWID':'continent'})
    annee_debut=donnee.loc[donnee['Year'].idxmin()]
    annee_fin=donnee.loc[donnee['Year'].idxmax()]
    debut_annee=annee_debut['Year']
    fin_annee=annee_fin['Year']
    return donnee,debut_annee,fin_annee

def madagascar(donnee_mada):
    annee=1990
    pib_liste=[]
    for _ in range(3):
        pib_de_l_annee=donnee_mada[donnee_mada['Year']==annee]
        pib_liste.append(pib_de_l_annee['pib'].iloc[0])
        annee+=10
    annee_fin=donnee_mada.loc[donnee_mada['Year'].idxmax()]
    pib_liste.append(annee_fin['pib'])
    return pib_liste

def croissance(donnee_pays,debut,fin):
    donnee_pays=donnee_pays.copy()
    annee_debut=donnee_pays[donnee_pays['Year']==debut]
    annee_fin=donnee_pays[donnee_pays['Year']==fin]
    variation=((annee_fin['pib'].values[0]/annee_debut['pib'].values[0])-1)*100 # base 100
    variation=variation.round(1),annee_debut['Year'].iloc[0],annee_fin['Year'].iloc[0]
    return variation

def courbe(donnees_pays):
    for pays in donnees_pays:
        tableau_filtre=pays[['Year','pib']]
        plt.plot(tableau_filtre['Year'],tableau_filtre['pib'],label=pays['Entity'].iloc[0])
    plt.title("PIB par habitant")
    plt.xlabel("Années")
    plt.ylabel("PIB/Habitant")
    plt.tight_layout()
    plt.legend()
    plt.savefig("Courbes_pib_per_capita_comparaison.png")
    plt.show()

def titre(texte):
    print("\n" + "=" * 50)
    print(texte)
    print("=" * 50)

# ______PRINCIPAL________
def main():
    titre("A VOIR AVANT L'ANALYSE")

    donnee_complete,annee_debut,annee_fin=lire_fichier(FICHIER)
    mada_donnee=donnee_complete[donnee_complete['Code']=='MDG']
    print("les noms des colones utilisées pour l'analyse\n",donnee_complete.head(0))
    ligne_et_colone=donnee_complete.shape
    print("soit",ligne_et_colone[1],"colones",'et', ligne_et_colone[0], "lignes")
    print('notre analyse commence en', annee_debut,'et se termine en', annee_fin,'\n')

    titre("Le PIB par habitant à Madagascar")

    print("les pib par habitant de mada pour 1990, 2000, 2010 et 2025 sont successivement:")
    pib_par_habitant=madagascar(mada_donnee)
    for pib in pib_par_habitant:
        print(pib)

    variation,debut_mada,fin_mada=croissance(mada_donnee,annee_debut,annee_fin)
    print(f"\nla variation du PIB par habitant de Madagascar du {debut_mada} en {fin_mada}")
    print(f"est de {variation} %")

    titre("COMPARAISON de quelques pays africains avec Madagascar")
    donnee_pays=[]
    variation_pays={}
    for code in CODE_PAYS:
        donnee_pays.append(donnee_complete[donnee_complete['Code']==code])

    for pays in donnee_pays:
        pib_variation=(croissance(pays,annee_debut,annee_fin))[0]
        nom=pays['Entity'].iloc[0]
        variation_pays[nom]=pib_variation
    print('De',annee_debut,'en',annee_fin,', la variation:')
    for nom, valeur in variation_pays.items():
        print(nom, valeur,sep=': ',end=" %\n")

    courbe(donnee_pays)

if __name__=="__main__":
    main()






import pandas as pd
import matplotlib.pyplot as plt

def lecture_donnee(fichier,colone_1,colone_2,colone_nouvel1,colone_nouvel2):
    donnee=pd.read_csv(fichier)
    donnee=donnee.rename(columns={colone_1:colone_nouvel1,colone_2:colone_nouvel2})
    return donnee

def filtrer_donnee(donnee,nom_continent):
    donnee_filtree=donnee[donnee['continent']==nom_continent]
    donnee=donnee_filtree[donnee_filtree['Year'].isin([1990,2025])]
    tableau=donnee.pivot(index='Entity',columns='Year',values='pib')
    return tableau

def variation_en_prct(donnee):
    pib_annee1=donnee[1990]
    pib_annee2=donnee[2025]
    donnee['variation']=((pib_annee2/pib_annee1)-1)*100
    return donnee

def classement(donnee):
    classement=donnee.sort_values(by='variation',ascending=False)
    return classement

def graphe(liste_des_noms,liste_des_variations):
   noms = liste_des_noms ; valeurs = liste_des_variations
   couleurs = ['red' if nom == 'Madagascar' else 'tab:blue' for nom in noms]
   plt.title("La variation du PIB/habitant des pays africains de 1990 à 2025 en %")
   plt.xlabel("Variation du PIB/habitant (%)")
   plt.barh(noms, valeurs, color=couleurs)
   plt.gca().invert_yaxis()   # le premier en haut
   plt.tight_layout()
   plt.savefig("classement.png")  
   plt.show()

def titre(texte):
    i="="*len(texte)
    print(i,"\n",texte,"\n",i)

def main():
    # ____PRINCIPAL____
    FICHIER="gdp-per-capita-worldbank.csv"
    CONTINENT='Africa'

    gdp_colone_bon=lecture_donnee(FICHIER,'GDP per capita',"World region according to OWID",'pib',"continent")
    gdp_filtre=filtrer_donnee(gdp_colone_bon,CONTINENT)

    pib=gdp_filtre.dropna()

    tableau_variation=variation_en_prct(pib)
    classement_pays=classement(tableau_variation).sort_values(by='variation',ascending=False)
    quelques_pays=10
    print("variation entre 1990 et 2025:".upper())
    print()
    titre(F"Les {quelques_pays} pays africains qui ont la variation du PIB/habitant les plus élevés:")
    print(classement_pays['variation'].head(quelques_pays))
    print()
    titre(f"Les {quelques_pays} pays avec la variation PIB/habitant les moins élevés:")
    print(classement_pays['variation'].tail(quelques_pays))
    print()
    
    liste_pays=list(classement_pays.index)
    liste_variations=list(classement_pays['variation'])
    nombre_pays=len(classement_pays)
    mada_rang=list(classement_pays.index).index('Madagascar') + 1
    mada_variation=classement_pays.loc['Madagascar']
    premier_rang=classement_pays.iloc[0]
    dernier_rang=classement_pays.iloc[-1]
    
    graphe(liste_pays,liste_variations)

    titre("Conclusion")
    print(f"{nombre_pays} pays {CONTINENT} ont des données complètes et sont dans ce classement")
    print(f"{premier_rang.name} est au premier rang, {dernier_rang.name} est au dernier.")
    if CONTINENT=='Africa':
        print(f"La Guinée équatoriale est donc au premier rang avec cette variation de {premier_rang.values[-1]:,.2f} % qui écrase toute autre valeur")
    print(f"Madagascar est au {mada_rang}ième rang sur {nombre_pays} pays, avec une variation de {mada_variation['variation']:,.2f}")
if __name__=="__main__":
    main()
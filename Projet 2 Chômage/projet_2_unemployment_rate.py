import pandas as pd
import matplotlib.pyplot as plt
FICHIER="unemployment-rate.csv"
def charger_madagascar(fichier):
    donnee=pd.read_csv(fichier)
    donnee=donnee.sort_values(by='Year',ascending=True)
    madagascar=donnee[donnee['Code']=='MDG'].copy()
    return donnee,madagascar

def moyenne_par_decennie(donne_mada):
    donne_mada=donne_mada.copy()
    donne_mada['decennie']=10*(donne_mada['Year']//10)
    toutes_decennies=donne_mada["decennie"].nunique()
    nombre_annees_decennie_2020=donne_mada.loc[donne_mada["decennie"]== 2020,'Year'].nunique()
    moyennes=donne_mada.groupby(donne_mada['decennie'])['Unemployment rate'].mean()
    return moyennes,nombre_annees_decennie_2020,toutes_decennies

def annees_remarquables(donne_mada,nombre_max,nombre_min):
    donne_mada=donne_mada.copy()
    annee_taux_max=donne_mada.loc[donne_mada['Unemployment rate'].idxmax()]
    annee_taux_min=donne_mada.loc[donne_mada['Unemployment rate'].idxmin()]
    quelques_annees_max=donne_mada.sort_values("Unemployment rate",ascending=False).head(nombre_max)
    quelques_annees_min=donne_mada.sort_values("Unemployment rate",ascending=True).head(nombre_min)
    return annee_taux_max,annee_taux_min,quelques_annees_max,quelques_annees_min

def tracer_courbe(donnee_mada,depuis):
    donnee_mada=donnee_mada.copy()
    tableau_filtre=donnee_mada[donnee_mada['Year']>=depuis]
    ax = tableau_filtre.plot(x="Year",y="Unemployment rate",marker="o",figsize=(10, 5),legend=False)
    ax.set_title(f"Taux de chômage à Madagascar depuis {depuis}")
    ax.set_xlabel("Année")
    ax.set_ylabel("Taux de chômage (%)")
    ax.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(f"Courbe_chomage_depuis_{depuis}.png", dpi=300)
    # plt.show()
    plt.close()

def graphique_en_bar(chomage_decennies):
    chomage_decennies.plot(kind='bar',figsize=(10,5),legend=None)
    plt.title('Chômage par décennie')
    plt.xlabel("Année")
    plt.ylabel("Taux de chômage (%)")
    plt.tight_layout()
    plt.xticks(rotation=45)
    plt.savefig("Chômage par décennie.png", dpi=300)
    # plt.show()
    plt.close()

def comparaison(les_donnees,code_pays,nom_pays):
    les_donnees=les_donnees.copy()
    donnees_filtrees=les_donnees[les_donnees['Code'].isin(code_pays)]
    for nom in donnees_filtrees['Entity'].unique():
        sous_tableau = donnees_filtrees[donnees_filtrees['Entity']==nom]
        courbe=sous_tableau.groupby('Year')['Unemployment rate'].mean()
        courbe.plot(x='Year',y='Unemployment rate',label=nom,figsize=(10,6))
    plt.title(f"Comparaison Madagascar-{nom_pays}")
    plt.xlabel("Année")
    plt.ylabel("Taux de chômage")
    plt.tight_layout()
    plt.legend()
    plt.savefig(f"Comparaison_mada_{nom_pays}.png", dpi=300)
    # plt.show()
    plt.close()

def variation_annuelle(donnee_mada):
    donnee_mada=donnee_mada.copy()
    donnee_mada["variation"]=donnee_mada['Unemployment rate'].sort_values(ascending=True).pct_change(fill_method=None)*100
    graphique_bar=donnee_mada
    graphique_bar.plot(kind="barh")
    plt.title("Variation annuelle du chômage à Madagascar")
    plt.tight_layout()
    plt.ylabel("Taux de variation en %")
    plt.xlabel("Année")
    plt.savefig("Chômage_variation_annuelle_Mada.png", dpi=300)
    plt.show()
    plt.close()


def titre(texte):
    print("\n" + "=" * 50)
    print(texte)
    print("=" * 50)

def main():
    # --- PROGRAMME PRINCIPAL ---
    titre("Information importante sur les données avant l'analyse")
    toute_donnee,mada_donnee=charger_madagascar(FICHIER)
    annee_debut=mada_donnee.loc[mada_donnee['Year'].idxmin()]
    annee_fin=mada_donnee.loc[mada_donnee['Year'].idxmax()]
    chomage_par_decennie,decennie_de_2020,nombre_decennies=moyenne_par_decennie(mada_donnee)
    
    print(f"L'analyse est comprise entre: {annee_debut['Year']} à {annee_fin['Year']} soit sur {annee_fin['Year']-annee_debut['Year']+1} années et {nombre_decennies} décennies")
    print(f"(nombre de ligne, nombre de colone)={mada_donnee.shape}")
    print("Valeurs manquantes :")
    print(mada_donnee[["Year", "Unemployment rate"]].isna().sum())
    
    annees_en_doubles=mada_donnee["Year"].copy().duplicated().sum()
    if annees_en_doubles==0:
        print("\nAucune année en double.")
    else:
        print(f"\nAttention!:il y a {annees_en_doubles} années en double")

    titre(f'Taux de chômage moyenne par décennie (%)')
    print(chomage_par_decennie)
    print(f'la décennie de 2020 a {decennie_de_2020} années')
    titre('Les années remarquables')
    # QUELQUES TAUX MAX OU MIN 
    nombre_annees_max=3
    nombre_annees_min=2

    taux_max,taux_min,quelques_max,quelques_min=annees_remarquables(mada_donnee,nombre_annees_max,nombre_annees_min)
    print(f"En {taux_max['Year']}, le taux de chômage le plus élevé: {taux_max['Unemployment rate']} %")
    print(f"En {taux_min['Year']}, le taux de chômage le plus faible: {taux_min['Unemployment rate']} %")

    print(f"\nles {nombre_annees_max} taux de chômage les plus élevés:\n{quelques_max[['Unemployment rate','Year']]}")
    print(f"les {nombre_annees_min} taux de chômage les plus faibles:\n{quelques_min[['Unemployment rate','Year']]}")

    serie = mada_donnee[["Unemployment rate","Year"]]
    premiere_annee=serie.iloc[0]          # première valeur de la serie (1991)
    derniere_annee=serie.iloc[-1]         # dernière valeur de la serie (2025)

    print(f"Année: {premiere_annee['Year']:.0f} taux: {premiere_annee['Unemployment rate']} %")
    print(f"Année: {derniere_annee['Year']:.0f} taux: {derniere_annee['Unemployment rate']} %")
    titre(f"Entre {premiere_annee['Year']:.0f} et {derniere_annee['Year']:.0f}: ")
    taux_debut = premiere_annee["Unemployment rate"]
    taux_fin = derniere_annee["Unemployment rate"]
    variation = taux_fin - taux_debut
    variation_pourcentage=(variation/taux_debut)*100  # si le taux_début est égal à zero ---> ERREUR
    if variation > 0:
        print(f"Le chômage a augmenté de {abs(variation):.2f} points et a augmenté de {abs(variation_pourcentage):.2f} %")
    elif variation<0:
        print(f"Le chômage a diminué de {abs(variation):.2f} points et a diminué de {abs(variation_pourcentage):.2f} %")
    else:
        print("Le chômage est resté stable")
    titre('La variation annuelle :')
    mada_donnee["variation annuelle (%)"] =serie['Unemployment rate'].pct_change(fill_method=None)*100
    # print(mada_donnee["variation annuelle (%)"])
    ligne_max = mada_donnee.loc[mada_donnee["variation annuelle (%)"].idxmax()]
    ligne_min = mada_donnee.loc[mada_donnee["variation annuelle (%)"].idxmin()]
    print(f"la variation la plus élevée: {ligne_max['variation annuelle (%)']:.2f} % en {ligne_max['Year']:.0f}\nla plus forte baisse : {ligne_min['variation annuelle (%)']:.2f} % en {ligne_min['Year']:.0f}")

    debut_du_courbe=1991
    tracer_courbe(mada_donnee,debut_du_courbe)
    graphique_en_bar(chomage_par_decennie)

    pays_codes=['MDG']
    nom_pays_a_comparer='Senegal'
    code_pays_a_comparer_a_mada='SEN'
    pays_codes.append(code_pays_a_comparer_a_mada)
    comparaison(toute_donnee,pays_codes,nom_pays_a_comparer)
    print(variation_annuelle(mada_donnee))

if __name__=="__main__":
    main()
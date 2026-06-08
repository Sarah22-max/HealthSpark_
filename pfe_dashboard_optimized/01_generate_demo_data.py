"""
Script pour générer des données de démonstration réalistes
Simule le dataset Infectious Disease Prediction de Kaggle
"""

import pandas as pd
import numpy as np
import os

def generate_demo_data():
    """Génère des données de démonstration réalistes"""
    np.random.seed(42)
    
    diseases = [
        'Influenza', 'Tuberculosis', 'Measles', 'Pertussis', 'Mumps', 
        'Hepatitis A', 'Hepatitis B', 'Salmonella', 'Shigella', 'Legionella',
        'Lyme Disease', 'West Nile Virus', 'Meningitis', 'Pneumonia', 'COVID-19'
    ]
    
    counties = [
        'Los Angeles', 'San Diego', 'San Francisco', 'Sacramento', 'Alameda',
        'Santa Clara', 'Orange', 'Riverside', 'San Bernardino', 'Contra Costa',
        'Fresno', 'Kern', 'Ventura', 'San Mateo', 'Sonoma', 'Solano',
        'Tulare', 'Santa Barbara', 'Monterey', 'Placer'
    ]
    
    years = list(range(2001, 2015))
    sexes = ['Male', 'Female', 'Total']
    
    data = []
    
    print("🔄 Génération des données de démonstration...")
    
    for disease in diseases:
        for county in counties:
            for year in years:
                for sex in sexes:
                    # Générer un nombre de cas réaliste
                    base_count = np.random.randint(10, 500)
                    
                    # Ajouter une tendance temporelle
                    trend = (year - 2001) * np.random.uniform(-5, 10)
                    
                    # Ajouter du bruit
                    noise = np.random.normal(0, 20)
                    
                    # Calculer le nombre final de cas
                    count = max(0, int(base_count + trend + noise))
                    
                    data.append({
                        'Disease': disease,
                        'County': county,
                        'Year': year,
                        'Sex': sex,
                        'Count': count
                    })
    
    df = pd.DataFrame(data)
    
    print(f"✅ {len(df)} lignes générées")
    print(f"   - {df['Disease'].nunique()} maladies")
    print(f"   - {df['County'].nunique()} comtés")
    print(f"   - {df['Year'].nunique()} années")
    print(f"   - {df['Sex'].nunique()} catégories de sexe")
    
    return df

def main():
    # Créer le répertoire data s'il n'existe pas
    os.makedirs('data', exist_ok=True)
    
    # Générer les données
    df = generate_demo_data()
    
    # Sauvegarder les données
    output_path = 'data/infectious-disease-train.csv'
    df.to_csv(output_path, index=False)
    
    print(f"\n💾 Données sauvegardées dans : {output_path}")
    print(f"   Taille du fichier : {os.path.getsize(output_path) / 1024:.2f} KB")
    
    # Afficher un aperçu
    print("\n📊 Aperçu des données :")
    print(df.head(10))
    print("\n📈 Statistiques :")
    print(df['Count'].describe())

if __name__ == '__main__':
    main()

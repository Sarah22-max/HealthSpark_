# Guide d'Utilisation — Dashboard Santé Publique

## 📖 Table des Matières

1. [Installation](#installation)
2. [Lancement du Dashboard](#lancement-du-dashboard)
3. [Navigation](#navigation)
4. [Utilisation des Pages](#utilisation-des-pages)
5. [Filtres et Interactions](#filtres-et-interactions)
6. [Export de Données](#export-de-données)
7. [Troubleshooting](#troubleshooting)

---

## Installation

### Étape 1 : Installer Python

Assurez-vous que Python 3.7+ est installé :

```bash
python --version
```

### Étape 2 : Installer les dépendances

```bash
pip install -r requirements.txt
```

Ou manuellement :

```bash
pip install streamlit plotly pandas numpy scikit-learn xgboost joblib matplotlib seaborn
```

### Étape 3 : Préparer les données

**Option A** : Utiliser vos propres données Kaggle

1. Téléchargez le dataset depuis [Kaggle](https://www.kaggle.com/datasets/infectious-disease-prediction)
2. Placez `infectious-disease-train.csv` dans le dossier `data/`

**Option B** : Générer des données de démonstration

```bash
python 01_generate_demo_data.py
```

---

## Lancement du Dashboard

### Démarrer Streamlit

```bash
streamlit run 06_dashboard.py
```

### Accès

Le dashboard s'ouvrira automatiquement à :
```
http://localhost:8501
```

Si ce n'est pas le cas, ouvrez manuellement cette URL dans votre navigateur.

### Arrêter le Dashboard

Appuyez sur `Ctrl+C` dans le terminal.

---

## Navigation

### Sidebar (Barre Latérale)

La sidebar contient :

1. **Titre du Projet** : "Dashboard Santé Publique"
2. **Slider de Période** : Filtre global 2001-2014
3. **Sélecteur de Page** : 4 pages principales
4. **Stack Technique** : Informations sur les technologies utilisées

### Pages Disponibles

Cliquez sur l'une des 4 options dans la sidebar :

- 📊 **Vue générale (KPIs)**
- 🦠 **Exploration des maladies**
- 🤖 **Prédictions ML**
- 🚨 **Points d'intervention prioritaires**

---

## Utilisation des Pages

### PAGE 1 : 📊 Vue Générale (KPIs)

#### Composants

1. **4 Cards KPI** (haut de page)
   - Total Cas
   - Maladies Distinctes
   - Comtés Touchés
   - Années Couvertes

2. **Courbe Évolution Annuelle**
   - Affiche la tendance des cas de 2001 à 2014
   - Zone remplie sous la courbe
   - Couleur orange (#E85D24)

3. **Top 10 Maladies**
   - Bar chart horizontal
   - Couleurs dégradées (YlOrRd)
   - Les maladies les plus fréquentes en haut

4. **Répartition par Sexe**
   - Donut chart (gauche)
   - Bar chart (droite)
   - Exclut la catégorie "Total"

#### Interactions

- Le slider de période dans la sidebar affecte tous les graphiques
- Survolez les graphiques pour voir les valeurs exactes
- Cliquez sur les légendes pour masquer/afficher des séries

---

### PAGE 2 : 🦠 Exploration des Maladies

#### Composants

1. **Sélecteur de Maladie**
   - Dropdown pour choisir une maladie
   - Affecte tous les graphiques de la page

2. **Filtre par Sexe**
   - Multi-select (Male, Female, Total)
   - Sélection multiple possible

3. **3 Métriques Clés**
   - Total Cas : nombre total pour cette maladie
   - Comtés Touchés : nombre de comtés affectés
   - Année Pic : année avec le plus de cas

4. **Line Chart - Évolution Temporelle**
   - Affiche la tendance par sexe
   - Permet de voir les différences entre hommes et femmes
   - Marqueurs sur chaque point

5. **Carte Mapbox Interactive**
   - Affiche les comtés californiens
   - Taille des bulles = nombre de cas
   - Couleurs dégradées (YlOrRd)
   - Survolez pour voir le comté et le nombre de cas
   - Contrôles : zoom, pan, reset

6. **Tableau Top 10 Comtés**
   - Liste les 10 comtés les plus touchés
   - Gradient de couleur sur la colonne "Count"

#### Interactions

- Changez la maladie pour mettre à jour tous les graphiques
- Sélectionnez/désélectionnez les sexes pour filtrer
- Zoomez et déplacez-vous sur la carte
- Cliquez sur les lignes du tableau pour les trier

---

### PAGE 3 : 🤖 Prédictions ML

#### Composants

1. **3 Cards Métriques**
   - XGBoost (⭐ meilleur modèle) : R²=0.87, RMSE=142, MAE=98
   - Random Forest : R²=0.82, RMSE=165, MAE=115
   - Gradient Boosting : R²=0.80, RMSE=178, MAE=125

2. **Graphique Comparatif**
   - 3 subplots (R², RMSE, MAE)
   - Barres colorées par modèle
   - Meilleur modèle avec bordure dorée

3. **Scatter Plot Réel vs Prédit**
   - Points semi-transparents
   - Ligne y=x en pointillé gris
   - Titre avec métriques

4. **Simulateur de Prédiction**
   - Sélectionnez une maladie
   - Sélectionnez un comté
   - Choisissez une année (2001-2030)
   - Cliquez sur "🔮 Prédire"
   - Affiche le résultat

#### Interactions

- Survolez les barres pour voir les valeurs exactes
- Cliquez sur les points du scatter plot pour voir les détails
- Utilisez le simulateur pour faire des prédictions personnalisées

---

### PAGE 4 : 🚨 Points d'Intervention Prioritaires

#### Composants

1. **Filtres**
   - Multi-select des niveaux de risque (Critique, Élevé, Modéré, Stable)
   - Slider pour le nombre de zones à afficher (5-30)

2. **3 Métriques Clés**
   - Zones Critiques : nombre de zones avec croissance > 75%
   - Croissance Max : taux de croissance maximum
   - Maladie Plus Risquée : maladie avec la plus forte croissance moyenne

3. **Tableau des Zones Prioritaires**
   - Maladie, Comté, Croissance (%), Niveau Risque
   - Trié par croissance décroissante
   - Gradient de couleur YlOrRd

4. **Carte Mapbox des Zones à Risque**
   - Couleurs par niveau de risque :
     - 🔴 Critique : Orange foncé (#E85D24)
     - 🟠 Élevé : Orange (#FF9500)
     - 🟡 Modéré : Or (#FFD700)
     - ✅ Stable : Vert (#1D9E75)
   - Taille des bulles = taux de croissance

5. **Top 10 Maladies à Plus Forte Croissance**
   - Bar chart horizontal
   - Gradient de couleur YlOrRd

6. **Bouton Export CSV**
   - Télécharge les zones prioritaires
   - Nom du fichier : `zones_prioritaires_YYYYMMDD_HHMMSS.csv`

#### Interactions

- Sélectionnez les niveaux de risque pour filtrer
- Ajustez le slider pour voir plus ou moins de zones
- Zoomez sur la carte pour voir les détails
- Cliquez sur "Télécharger CSV" pour exporter les données

---

## Filtres et Interactions

### Slider de Période Global

**Localisation** : Sidebar, en haut

**Fonction** : Filtre TOUTES les visualisations du dashboard

**Utilisation** :
1. Déplacez le curseur gauche pour changer l'année de début
2. Déplacez le curseur droit pour changer l'année de fin
3. Tous les graphiques se mettent à jour automatiquement

**Exemple** :
- Sélectionnez 2005-2010 pour voir uniquement les données de cette période
- Les KPIs, graphiques et cartes s'actualisent immédiatement

### Graphiques Interactifs Plotly

Tous les graphiques Plotly offrent :

- **Hover** : Survolez pour voir les valeurs exactes
- **Zoom** : Cliquez et glissez pour zoomer
- **Pan** : Maintenez Shift et glissez pour déplacer
- **Reset** : Double-cliquez pour réinitialiser
- **Légende** : Cliquez sur les éléments de légende pour les masquer/afficher
- **Download** : Cliquez sur l'icône caméra pour télécharger l'image

---

## Export de Données

### Télécharger un Graphique

1. Survolez le graphique Plotly
2. Cliquez sur l'icône caméra (📷) en haut à droite
3. Choisissez le format (PNG, SVG, etc.)

### Télécharger les Zones Prioritaires (CSV)

1. Allez à la page **"🚨 Points d'intervention prioritaires"**
2. Ajustez les filtres si nécessaire
3. Cliquez sur le bouton **"📥 Télécharger CSV des zones prioritaires"**
4. Le fichier se télécharge automatiquement

### Utiliser les Données Exportées

Les données CSV peuvent être ouvertes avec :
- Excel
- Google Sheets
- Python (pandas)
- Tout éditeur de texte

---

## Troubleshooting

### Problème : "ModuleNotFoundError: No module named 'streamlit'"

**Solution** :
```bash
pip install streamlit
```

### Problème : "FileNotFoundError: data/infectious-disease-train.csv"

**Solution** :
1. Vérifiez que le fichier CSV existe dans le dossier `data/`
2. Ou générez des données de démonstration :
   ```bash
   python 01_generate_demo_data.py
   ```

### Problème : Le dashboard est très lent

**Causes possibles** :
- Données très volumineuses
- Connexion Internet lente (pour les cartes Mapbox)
- Ordinateur avec peu de ressources

**Solutions** :
- Réduisez la période avec le slider
- Fermez les autres applications
- Attendez le chargement complet

### Problème : Les cartes Mapbox ne s'affichent pas

**Causes possibles** :
- Pas de connexion Internet
- Bloqueur de publicités
- Problème avec le navigateur

**Solutions** :
- Vérifiez votre connexion Internet
- Désactivez les bloqueurs de publicités
- Essayez avec un autre navigateur (Chrome, Firefox, Safari)

### Problème : Le simulateur de prédiction affiche "Modèle non trouvé"

**Solution** :
- C'est normal si vous n'avez pas d'étape de machine learning
- Le dashboard génère des prédictions simulées
- Pour utiliser les vrais modèles, placez les fichiers .pkl dans `models/`

### Problème : Les données de démonstration sont différentes à chaque lancement

**Explication** :
- Les données sont générées aléatoirement à chaque lancement
- C'est normal et attendu

**Solution** :
- Utilisez vos propres données Kaggle pour des résultats cohérents

---

## Conseils d'Utilisation

### Pour une Présentation

1. Préparez vos données à l'avance
2. Testez le dashboard avant la présentation
3. Utilisez le mode plein écran (F11)
4. Préparez des captures d'écran des graphiques importants

### Pour l'Analyse

1. Commencez par la page "Vue générale" pour comprendre les tendances
2. Explorez les maladies individuelles avec la page "Exploration"
3. Identifiez les zones prioritaires avec la page "Points d'intervention"
4. Exportez les données pour une analyse plus approfondie

### Pour la Performance

1. Utilisez le slider de période pour réduire le volume de données
2. Fermez les onglets inutiles du navigateur
3. Redémarrez le dashboard si les performances se dégradent

---

## Support et Ressources

- **Documentation Streamlit** : https://docs.streamlit.io/
- **Documentation Plotly** : https://plotly.com/python/
- **Dataset Kaggle** : https://www.kaggle.com/datasets/infectious-disease-prediction

---

*Guide d'utilisation — Dashboard Santé Publique PFE*
*SARA BENRAHMOUNE — BTS AL KENDI 2024-2025*

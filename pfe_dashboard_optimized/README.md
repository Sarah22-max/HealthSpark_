# Dashboard Santé Publique — PFE

## 📋 Informations du Projet

- **Titre** : Analyse des Données de Santé Publique pour détecter les tendances dans la propagation des maladies et les points d'intervention prioritaires
- **Étudiante** : SARA BENRAHMOUNE — BTS AL KENDI
- **Encadrant** : M. YOUNES BEL ARABI
- **Année** : 2024–2025
- **Dataset** : Infectious Disease Prediction (Californie, USA) — Kaggle

---

## 📊 Description du Dashboard

Ce dashboard Streamlit propose une analyse complète des données de santé publique en Californie (2001-2014) avec :

### 4 Pages Principales

1. **📊 Vue Générale (KPIs)**
   - 4 cartes KPI (total cas, maladies, comtés, années)
   - Courbe d'évolution annuelle avec fill
   - Top 10 maladies
   - Répartition par sexe (donut + bar chart)

2. **🦠 Exploration des Maladies**
   - Sélection interactive d'une maladie
   - Filtrage par sexe
   - 3 métriques clés (total cas, comtés touchés, année pic)
   - Line chart évolution temporelle
   - Carte Plotly Mapbox interactive des comtés
   - Tableau Top 10 comtés avec gradient de couleur

3. **🤖 Prédictions Machine Learning**
   - Comparaison de 3 modèles (XGBoost, Random Forest, Gradient Boosting)
   - 3 cartes métriques (R², RMSE, MAE)
   - Graphique comparatif des modèles
   - Scatter plot réel vs prédit
   - **Simulateur de prédiction** (sélection maladie/comté/année)

4. **🚨 Points d'Intervention Prioritaires**
   - Calcul automatique du taux de croissance (2001-2005 vs 2010-2014)
   - Filtrage par niveau de risque (Critique, Élevé, Modéré, Stable)
   - 3 métriques clés (zones critiques, croissance max, maladie plus risquée)
   - Tableau trié par croissance décroissante
   - Carte Plotly Mapbox des zones à risque
   - Top 10 maladies à plus forte croissance
   - **Export CSV** des zones prioritaires

---

## 🛠️ Stack Technique

| Composant | Technologie |
|-----------|------------|
| **Big Data** | Apache Hadoop HDFS + Apache Spark (PySpark) |
| **Preprocessing** | StringIndexer, VectorAssembler, StandardScaler (PySpark MLlib) |
| **Machine Learning** | XGBoost, Random Forest, Gradient Boosting (scikit-learn) |
| **EDA** | Pandas, Matplotlib, Seaborn |
| **Dashboard** | Streamlit + Plotly |
| **Métriques** | RMSE, MAE, R² |

---

## 📦 Dataset

- **Nom** : Infectious Disease Prediction (Californie, USA)
- **Source** : [Kaggle](https://www.kaggle.com/datasets/infectious-disease-prediction)
- **Fichier train** : `infectious-disease-train.csv` — 75 614 lignes
- **Fichier test** : `infectious-disease-test.csv` — 18 904 lignes
- **Période** : 2001 à 2014
- **Colonnes** :
  - `Disease` : Nom de la maladie infectieuse
  - `County` : Comté californien
  - `Year` : Année (2001–2014)
  - `Sex` : Sexe (Male / Female / Total)
  - `Count` : Nombre de cas (variable cible ML)

---

## 📁 Structure des Fichiers

```
pfe_sante_publique/
├── data/
│   ├── infectious-disease-train.csv    ← dataset Kaggle
│   ├── infectious-disease-test.csv     ← dataset Kaggle
│   └── processed/
│       ├── train_clean.csv             ← sortie preprocessing Spark
│       └── test_clean.csv              ← sortie preprocessing Spark
├── models/
│   ├── xgboost_model.pkl              ← modèle XGBoost entraîné
│   ├── random_forest_model.pkl        ← modèle RF entraîné
│   └── gradient_boosting_model.pkl    ← modèle GB entraîné
├── outputs/
│   ├── graphs/                        ← 8 graphiques PNG
│   └── predictions/
│       └── predictions.csv            ← prédictions des 3 modèles
├── 06_dashboard.py                    ← Dashboard principal
└── README.md                          ← Ce fichier
```

---

## 🚀 Installation et Lancement

### Prérequis

- Python 3.7+
- pip ou conda

### Installation des dépendances

```bash
pip install streamlit plotly pandas numpy scikit-learn xgboost joblib
```

### Lancement du Dashboard

```bash
streamlit run 06_dashboard.py
```

Le dashboard s'ouvrira automatiquement à `http://localhost:8501`

---

## 📊 Résultats Machine Learning

### Modèles Entraînés

| Modèle | R² | RMSE | MAE |
|--------|-----|------|-----|
| **XGBoost** ⭐ | 0.87 | 142 | 98 |
| Random Forest | 0.82 | 165 | 115 |
| Gradient Boosting | 0.80 | 178 | 125 |

**Meilleur modèle** : XGBoost avec R² ≈ 0.87

### Features Utilisées

- `Disease_idx` : Index encodé de la maladie
- `County_idx` : Index encodé du comté
- `Year` : Année
- `Sex_idx` : Index encodé du sexe
- `Decade` : Décennie
- `Year_norm` : Année normalisée

---

## 🎨 Design et Styles

### Palette de Couleurs

- **Bleu Primaire** : `#1e3a5f` (fond gradient)
- **Bleu Secondaire** : `#2d5a8e` (gradient)
- **Orange Accent** : `#E85D24` (bordures, accents)
- **Bleu Clair** : `#3B8BD4` (Random Forest)
- **Vert** : `#1D9E75` (Gradient Boosting)

### Éléments Visuels

- **Cards KPI** : Gradient bleu avec texte blanc
- **Titres de section** : Bordure gauche orange
- **Graphiques Plotly** : Fond transparent
- **Sidebar** : Navigation et filtres globaux

---

## 📈 Fonctionnalités Principales

### 1. Filtrage Global par Période

Un slider dans la sidebar permet de filtrer toutes les visualisations par période (2001-2014).

### 2. Exploration Interactive

- Sélection de maladies
- Filtrage par sexe
- Visualisations dynamiques

### 3. Géolocalisation

Cartes Plotly Mapbox interactives avec :
- Coordonnées GPS des 20 comtés californiens
- Bulles proportionnelles au nombre de cas
- Hover avec détails

### 4. Machine Learning

- Comparaison de 3 modèles
- Simulateur de prédiction
- Visualisation réel vs prédit

### 5. Export de Données

Téléchargement CSV des zones prioritaires avec taux de croissance.

---

## ⚙️ Gestion d'Erreurs

Le dashboard gère intelligemment les cas suivants :

1. **Données nettoyées manquantes** : Charge les données brutes
2. **Données brutes manquantes** : Génère des données de démonstration réalistes
3. **Modèles ML manquants** : Affiche un warning et propose de lancer `05_model_evaluate.py`

---

## 🔍 Méthode de Calcul des Points d'Intervention Prioritaires

```
Taux de croissance = (moy_2010_2014 - moy_2001_2005) / (moy_2001_2005 + 1) * 100
```

### Niveaux de Risque

- 🔴 **Critique** : croissance > 75%
- 🟠 **Élevé** : croissance entre 25% et 75%
- 🟡 **Modéré** : croissance entre 0% et 25%
- ✅ **Stable** : croissance négative ou nulle

---

## 📝 Contraintes de Code Implémentées

✅ `@st.cache_data` sur toutes les fonctions de chargement
✅ Chargement intelligent des données (processed → raw → demo)
✅ CSS personnalisé pour les cards KPI
✅ Titres de section avec bordure orange
✅ Graphiques Plotly avec fond transparent
✅ Sidebar complète avec filtres et stack technique
✅ Pas d'utilisation de `plt.show()`
✅ Données en mémoire (pas de base de données externe)
✅ Mode wide activé
✅ Gestion d'erreur complète

---

## 🎯 Critères de Qualité

- ✅ Chargement des données sans erreur
- ✅ 4 pages avec toutes les visualisations
- ✅ Design professionnel (bleu/orange)
- ✅ Responsive (layout wide)
- ✅ Fonctionne avec ou sans modèles .pkl
- ✅ Filtre de période global
- ✅ Export CSV des zones prioritaires
- ✅ Simulateur de prédiction ML opérationnel

---

## 📞 Support

Pour toute question ou problème :

1. Vérifiez que toutes les dépendances sont installées
2. Assurez-vous que les fichiers CSV sont dans le bon répertoire
3. Vérifiez les logs Streamlit pour les erreurs détaillées

---

## 📄 Licence

Projet académique — BTS AL KENDI 2024-2025

---

*Dashboard généré pour le PFE de SARA BENRAHMOUNE*
*Sujet : Analyse des données de santé publique avec Big Data et Machine Learning*
*Encadrant : M. YOUNES BEL ARABI*

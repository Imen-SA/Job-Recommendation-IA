# 🤖 Job Recommendation System using Web Scraping & NLP

![Python](https://img.shields.io/badge/Python-3.10-blue)
![BeautifulSoup](https://img.shields.io/badge/BeautifulSoup-WebScraping-green)
![Selenium](https://img.shields.io/badge/Selenium-Automation-orange)
![Scikit-Learn](https://img.shields.io/badge/ScikitLearn-ML-yellow)
![NLP](https://img.shields.io/badge/NLP-TextProcessing-purple)

Ce projet implémente un système de **recommandation d'offres d'emploi** basé sur des techniques de :

- 🌐 **Web Scraping** (LinkedIn & Indeed)
- 🧹 **Traitement du langage (NLP)**
- 🧠 **Machine Learning / Similarité**
- 📊 Analyse exploratoire des données métiers

---

## 🗂 Structure du projet

Job_Recommendation_IA/
│── Web_scrapping/ # Scripts LinkedIn / Indeed
│── Job_Recommendation_IA.ipynb # Notebook principal
│── requirements.txt # Dépendances Python
│── .gitignore # venv + cache exclus



---

## 🛠 Technologies utilisées

| Composant | Technologie |
|----------|-------------|
| Scraping | BeautifulSoup, Requests, Selenium |
| NLP      | NLTK / spaCy / TF-IDF |
| Modèle   | Similarité Cosine / KNN |
| Notebook | Jupyter / Pandas / Matplotlib |

---

## 🚀 Fonctionnalités principales

✔ Extraction de données d’emploi (titre, entreprise, description, compétences…)  
✔ Nettoyage et vectorisation TF-IDF  
✔ Recommandation de postes pertinents à partir d'un CV/Profil  
✔ Visualisation & analyse des tendances métiers  

---

## 🧪 Exemple d'utilisation

```python
from recommender import recommend_jobs

recommend_jobs("data engineer python etl big data")
📦 Installation

git clone https://github.com/Imen-SA/Job-Recommendation-IA.git
cd Job-Recommendation-IA
pip install -r requirements.txt
📄 Licence
Projet sous licence MIT – libres contributions bienvenues 😊

👩‍💻 Auteur
Imen SA
🔗 GitHub: https://github.com/Imen-SA



---

## 🎉 Voilà ! Prochaines étapes possibles

Tu peux ensuite ajouter :

🔹 Un script `recommender.py` pour prédire depuis la console  
🔹 Des captures d’écran dans un dossier `docs/`  
🔹 Un badge "Made with ❤️ in Tunisia" 🇹🇳

---

## Si tu veux, je peux t’aider à :

🔧 Générer le fichier `.gitignore` complet  
📚 Optimiser ton scraping LinkedIn & Indeed  
🧠 Améliorer ton modèle NLP (BERT, Sentence Transformers…)  
🎥 Préparer une vidéo démo pour ton portfolio


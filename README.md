<h1 align="center">
🚀 NLP Job Market Intelligence
</h1>

<h3 align="center">
🔍 Analyse intelligente du marché de l’emploi par NLP, Graphes & Clustering
</h3>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.9+-blue"/>
  <img src="https://img.shields.io/badge/NLP-Transformers-orange"/>
  <img src="https://img.shields.io/badge/Graph-Bipartite-green"/>
  <img src="https://img.shields.io/badge/Clustering-HDBSCAN-purple"/>
  <img src="https://img.shields.io/badge/Status-Research%20Project-success"/>
</p>

<hr/>

<h2>🧠 Objectif du projet</h2>

<p>
Ce projet vise à analyser <b>le marché de l’emploi international</b> à l’aide de techniques
avancées combinant :
</p>

<ul>
  <li>🧠 <b>NLP avancé</b> (Transformers, NER, embeddings sémantiques)</li>
  <li>🌐 <b>Sources multiples</b> (HuggingFace, Indeed, LinkedIn)</li>
  <li>📊 <b>Clustering non supervisé</b></li>
  <li>🧩 <b>Graphes bipartis et hétérogènes</b></li>
</ul>

<blockquote>
<b>Finalité :</b><br/>
Comprendre les tendances du marché, identifier les familles de métiers,
extraire les compétences dominantes et structurer l’information
pour des systèmes intelligents (RAG, recommandation, QA).
</blockquote>

<hr/>

<h2>📁 Structure du projet</h2>

<pre>
.
├── Web_scrapping/
│   ├── indeed_scraper.py
│   ├── linkedin_scraper.py
│   ├── indeed_jobs.csv
│   ├── linkedin_jobs_international.csv
│   └── requirements.txt
│
├── Job_Recommendation_IA.ipynb
├── requirements.txt
├── README.md
└── .gitignore
</pre>

<hr/>
<hr/>

<h2>🕷️ Web Scraping — Techniques & Bonnes pratiques</h2>

<p>
La collecte des offres d’emploi repose sur un <b>scraping contrôlé et robuste</b>
des plateformes de recrutement (Indeed, LinkedIn), en respectant
les contraintes techniques des sites dynamiques.
</p>

<hr/>

<h3>🔹 Technologie utilisée</h3>

<ul>
  <li><b>Selenium WebDriver</b> (Chrome)</li>
  <li>Gestion explicite du rendu JavaScript</li>
  <li>Scraping multi-pays & multi-métiers</li>
</ul>

<p>
Selenium est utilisé afin de :
</p>

<ul>
  <li>Interagir avec des pages dynamiques</li>
  <li>Cliquer sur les offres pour charger les descriptions complètes</li>
  <li>Simuler un comportement utilisateur réel</li>
</ul>

<hr/>

<h3>🔹 Navigation multi-pages & multi-requêtes</h3>

<ul>
  <li>Requêtes paramétrées par <b>métier</b> et <b>pays</b></li>
  <li>Pagination contrôlée (<code>start = page × 10</code>)</li>
  <li>Limitation du nombre de pages pour éviter le blocage</li>
</ul>

<p>
➡️ Cette stratégie permet une couverture internationale
tout en restant stable et reproductible.
</p>

<hr/>

<h3>🔹 Attente intelligente & synchronisation</h3>

<ul>
  <li><b>WebDriverWait</b> + <b>ExpectedConditions</b></li>
  <li>Attente explicite du chargement des éléments clés</li>
  <li>Fallback en cas d’élément manquant</li>
</ul>

<p>
📌 Avantage : évite les erreurs dues au chargement asynchrone
et améliore la fiabilité du scraping.
</p>

<hr/>

<h3>🔹 Extraction robuste des données</h3>

<ul>
  <li>Sélecteurs CSS ciblés et testés</li>
  <li>Fonction utilitaire <code>safe_find_text()</code></li>
  <li>Gestion des champs manquants (<code>N/A</code>)</li>
</ul>

<p>
Les informations extraites incluent :
</p>

<ul>
  <li>Titre du poste</li>
  <li>Entreprise</li>
  <li>Localisation</li>
  <li>Salaire (si disponible)</li>
  <li>Description du poste</li>
</ul>

<hr/>

<h3>🔹 Déduplication intelligente des offres</h3>

<p>
Afin d’éviter la collecte de doublons, chaque offre est identifiée par :
</p>

<ul>
  <li>Un <b>ID unique Indeed (job key)</b> : <code>data-jk</code></li>
  <li>Fallback via l’URL ou le bouton "Apply"</li>
</ul>

<p>
Une structure <b>Set</b> est utilisée pour :
</p>

<ul>
  <li>Vérifier l’unicité avant le clic</li>
  <li>Éviter le re-scraping inutile</li>
  <li>Améliorer les performances globales</li>
</ul>

<blockquote>
Cette approche garantit un dataset propre,
sans redondance d’offres.
</blockquote>

<hr/>

<h3>🔹 Anti-bot & comportement humain simulé</h3>

<ul>
  <li>Délais aléatoires entre les actions (<code>sleep(random)</code>)</li>
  <li>Scroll automatique avant clic</li>
  <li>Navigation progressive entre les pages</li>
</ul>

<p>
📌 Ces techniques réduisent le risque de détection
et de blocage par la plateforme.
</p>

<hr/>

<h3>🔹 Sauvegarde & traçabilité</h3>

<ul>
  <li>Sauvegarde finale au format <b>CSV UTF-8</b></li>
  <li>Ajout de l’ID unique dans le dataset</li>
  <li>Logs explicites pendant l’exécution</li>
</ul>

<p>
➡️ Le fichier généré est directement exploitable
pour les étapes NLP et Graph Analytics.
</p>


<h2>📊 Sources de données</h2>

<h3>🔹 Source 1 — HuggingFace</h3>
<ul>
  <li>Dataset : <b>lukebarousse/data_jobs</b></li>
  <li>Données structurées : poste, entreprise, pays, compétences</li>
</ul>

<h3>🔹 Source 2 — Indeed (Scraping)</h3>
<ul>
  <li>Descriptions complètes des postes</li>
  <li>Salaires (min / max / moyenne)</li>
  <li>Extraction automatique des compétences depuis le texte</li>
</ul>

<h3>🔹 Source 3 — LinkedIn (Scraping international)</h3>
<ul>
  <li>Titres multilingues</li>
  <li>Extraction sémantique des compétences depuis les titres</li>
</ul>

<hr/>

<h2>🧹 Nettoyage & Prétraitement</h2>

<ul>
  <li>✔ Normalisation Unicode</li>
  <li>✔ Suppression du bruit (remote, senior, junior, pays, villes…)</li>
  <li>✔ Nettoyage linguistique (stopwords EN / FR)</li>
  <li>✔ Harmonisation multi-sources</li>
  <li>✔ Déduplication intelligente</li>
</ul>

<p>
➡️ Résultat : <b>un dataset unifié, propre et exploitable pour l’IA</b>.
</p>

<hr/>

<h2>🧠 Extraction des compétences (Hard Skills)</h2>

<h3>🔹 Descriptions de postes — JobBERT</h3>

<ul>
  <li>NER spécialisé emploi</li>
  <li>Fusion d’entités consécutives</li>
  <li>Filtrage par score de confiance</li>
</ul>

<p><b>Évaluation :</b> Precision • Recall • F1-Score</p>

<h3>🔹 Titres LinkedIn — Approche hybride</h3>

<ul>
  <li><b>XLM-RoBERTa Large</b> pour le NER multilingue</li>
  <li><b>Flan-T5 Large</b> pour le raisonnement sémantique</li>
</ul>

<p>
➡️ Fusion NER + raisonnement pour détecter :
langages, outils et technologies.
</p>

<hr/>

<h2>🤖 Encodage sémantique</h2>

<ul>
  <li>Modèle : <b>Sentence-Transformers — all-mpnet-base-v2</b></li>
  <li>Embeddings du titre de poste</li>
  <li>Embeddings des compétences</li>
</ul>

<pre>
Embedding final = 0.75 × Titre + 0.25 × Skills
</pre>

<hr/>

<h2>🧠 Clustering non supervisé</h2>

<ul>
  <li>Algorithme : <b>HDBSCAN</b></li>
  <li>Robuste au bruit et aux outliers</li>
  <li>Détection automatique du nombre de clusters</li>
</ul>

<p>
<b>Métriques :</b> Silhouette • Calinski-Harabasz • Davies-Bouldin
</p>

<hr/>

<h2>🌐 Graph Analytics & GNN</h2>

<h3>🔹 Graphe biparti</h3>

<ul>
  <li>🧑‍💼 Postes (clusters métiers)</li>
  <li>🏢 Entreprises</li>
  <li>🧠 Compétences</li>
</ul>

<h3>🔹 GNN — Classification de postes</h3>

<pre>
SBERT Embeddings
        ↓
GCNConv + ReLU + Dropout
        ↓
GCNConv
        ↓
Logits (clusters métiers)
</pre>

<p>
Le message passing permet à chaque poste
d’intégrer ses compétences et ses entreprises associées.
</p>

<hr/>

<h2>🔗 Recommendation Engine — R-GCN</h2>

<ul>
  <li>Modèle relationnel (multi-types de liens)</li>
  <li>Link prediction poste → compétence</li>
  <li>Évaluation : Coverage@K • AUC • Average Precision</li>
</ul>

<hr/>

<h2>🤖 Graph-RAG — Question Answering</h2>

<pre>
Question utilisateur
        ↓
SBERT (embedding)
        ↓
Recherche vectorielle
        ↓
Traversal du graphe
        ↓
LLM local (LLaMA / Mistral)
        ↓
Réponse explicable
</pre>

<p>
Exemple :
<b>Quelles entreprises recrutent des profils avec Python et SQL ?</b>
</p>

<hr/>

<h2>🚀 Valeur ajoutée</h2>

<ul>
  <li>✔ NLP + Graph + Deep Learning</li>
  <li>✔ Pipeline complet Data → IA → Recommandation → QA</li>
  <li>✔ Approche scalable et explicable</li>
</ul>

<hr/>

<h2>🛠️ Installation & Exécution</h2>

<pre>
git clone https://github.com/your-username/nlp-job-market.git
cd nlp-job-market
pip install -r requirements.txt
</pre>

<p>
Puis ouvrir :
<b>Job_Recommendation_IA.ipynb</b>
</p>

<hr/>

<h2>👨‍💻 Auteur</h2>

<p>
<b>Imen Sammoud</b><br/>
Future Ingénieure IA / Data<br/>
NLP • Graphs • Machine Learning • Deep Learning
</p>

<hr/>

<blockquote>
⭐ Ce projet illustre une approche moderne et complète du NLP appliqué
au marché de l’emploi, intégrant sémantique, graphes et deep learning.
</blockquote>

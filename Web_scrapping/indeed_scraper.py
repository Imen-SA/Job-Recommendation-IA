import time
import re
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options

import pandas as pd
import random

# ------------------- CONFIG --------------------
JOBS = [
    # --- Data & IA ---
    "data engineer",
    "data scientist",
    "data analyst",
    "machine learning engineer",
    "ai engineer",
    "deep learning engineer",
    "data architect",

    # --- Développement logiciel ---
    "software engineer",
    "backend developer",
    "frontend developer",
    "full stack developer",
    "python developer",
    "java developer",
    "web developer",

    # --- Cloud & DevOps ---
    "cloud engineer",
    "devops engineer",
    "site reliability engineer",


]
COUNTRIES = [
    "United States", "Canada", "United Kingdom", "France", "Germany",
    "India", "Singapore", "Australia"
]
MAX_PAGES = 3 
OUTPUT_CSV = "indeed_jobs.csv"

options = Options()
options.add_argument("--start-maximized")
driver = webdriver.Chrome(options=options)

wait = WebDriverWait(driver, 10)

# ------------------- FONCTION UTILE --------------------
def safe_find_text(by, selector, max_wait=2):
    """Essaye de trouver un élément et retourne son texte ou None"""
    try:
        element = WebDriverWait(driver, max_wait).until(
            EC.presence_of_element_located((by, selector))
        )
        return element.text.strip()
    except:
        return None

# ------------------- SCRAPER --------------------
all_jobs = []
# NOUVEAU : Un ensemble (set) pour stocker les IDs des offres déjà scrapées.
# C'est la clé pour la déduplication rapide !
scraped_ids = set() 


for job in JOBS:
    for country in COUNTRIES:
        print(f"\n🌍 Scraping {job} - {country}")
        
        # J'ai rétabli MAX_PAGES pour scraper plusieurs pages
        for page in range(MAX_PAGES): 
            start = page * 10
            url = f"https://www.indeed.com/jobs?q={job.replace(' ', '+')}&l={country.replace(' ', '+')}&start={start}"
            print(f"➡️ Page {page + 1} | {url}")
            driver.get(url)

            # attendre que les offres apparaissent
            try:
                wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, "h2.jobTitle a.jcs-JobTitle")))
            except:
                print("⚠️ Aucun résultat sur cette page.")
                # Si vous atteignez une page vide au milieu, vous pouvez potentiellement 'break' ici si vous savez qu'il n'y aura plus de résultats
                continue

            # La liste 'offers' contient maintenant les éléments <a>
            offers = driver.find_elements(By.CSS_SELECTOR, "h2.jobTitle a.jcs-JobTitle")
            print(f"🧩 {len(offers)} offres détectées.")

            for i, offer in enumerate(offers):
                # 1. Tenter d'extraire l'ID UNIQUE (Job Key) de l'élément de la liste
                job_id = offer.get_attribute("data-jk")
                
                if not job_id:
                    # Fallback au cas où l'attribut 'data-jk' est manquant
                    href = offer.get_attribute("href")
                    if href and "jk=" in href:
                        match = re.search(r"jk=([^&]+)", href)
                        job_id = match.group(1) if match else None

                # 2. VÉRIFICATION DE LA DÉDUPLICATION AVANT DE CLIQUER
                if job_id and job_id in scraped_ids:
                    print(f"⏭️ Doublon détecté pour l'ID {job_id} ({i+1}/{len(offers)}). Offre ignorée.")
                    continue # Passe à l'offre suivante sans cliquer

                try:
                    # 3. CLIQUER et SCRAPER (seulement si l'offre est nouvelle)
                    if job_id:
                        scraped_ids.add(job_id) # Ajout de l'ID à l'ensemble (set)
                    else:
                        print(f"⚠️ ID unique non trouvé pour l'offre {i+1}. L'offre peut être un doublon.")


                    driver.execute_script("arguments[0].scrollIntoView(true);", offer)
                    time.sleep(random.uniform(1, 2))
                    
                    # Clic sur l'offre
                    offer.click()
                    time.sleep(random.uniform(2, 3))

                    # --- Extraction des informations principales ---
                    # Nous allons ajouter un sélecteur de secours pour l'ID au cas où
                    if not job_id:
                         # Tente d'extraire l'ID du bouton "Apply now" dans la vue détaillée
                        try:
                            apply_btn = driver.find_element(By.CSS_SELECTOR, '[data-indeed-apply-jk]')
                            job_id_fallback = apply_btn.get_attribute("data-indeed-apply-jk")
                            if job_id_fallback:
                                job_id = job_id_fallback
                                scraped_ids.add(job_id) # Ajout de l'ID découvert en détail
                        except:
                            pass # On continue si on ne le trouve pas

                    title = safe_find_text(By.CSS_SELECTOR, 'h2.jobsearch-JobInfoHeader-title')
                    company = (safe_find_text(By.CSS_SELECTOR, '[data-testid="inlineHeader-companyName"]')
                               or safe_find_text(By.CSS_SELECTOR, '[data-testid="company-name"]'))
                    location = (safe_find_text(By.CSS_SELECTOR, '[data-testid="job-location"]')
                                 or safe_find_text(By.CSS_SELECTOR, 'div[data-testid="text-location"]'))
                    salary = (safe_find_text(By.CSS_SELECTOR, '#salaryInfoAndJobType span')
                              or safe_find_text(By.XPATH, '//span[contains(text(),"$")]'))
                    job_type = safe_find_text(By.CSS_SELECTOR, '#salaryInfoAndJobType span.css-18poi35')

                    # --- Description du poste ---
                    desc = safe_find_text(By.ID, 'jobDescriptionText')

                    # --- Enregistrement ---
                    all_jobs.append({
                        "job_id": job_id or "N/A", # NOUVEAU : Ajoutez l'ID à votre DataFrame
                        "job_title": title or "N/A",
                        "company": company or "N/A",
                        "location": location or "N/A",
                        "salary": salary or "N/A",
                        "description": (desc[:500] + "...") if desc else "N/A",
                        "country": country,
                    })

                    print(f"✅ [{i+1}] {title} @ {company} ({location})")

                except Exception as e:
                    print(f"⚠️ Erreur sur offre {i+1}: {e}")
                    continue

            # petite pause entre les pages pour éviter d’être bloqué
            time.sleep(random.uniform(3, 5))

# ------------------- SAUVEGARDE --------------------
print(f"\n🎉 Scraping terminé. Nombre total d'offres : {len(all_jobs)}")
# NOUVEAU : Afficher le nombre d'IDs uniques (qui doit être proche de len(all_jobs))
print(f"🔑 Nombre d'IDs uniques collectés : {len(scraped_ids)}")

pd.DataFrame(all_jobs).to_csv(OUTPUT_CSV, index=False, encoding="utf-8-sig")
print(f"💾 Fichier sauvegardé : {OUTPUT_CSV}")

driver.quit()
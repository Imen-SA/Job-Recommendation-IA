import time
import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

# ===========================
# CONFIGURATION
# ===========================
SEARCH_QUERY = "Data"
MAX_JOBS_PER_COUNTRY = 200  # 0 = pas de limite
WAIT = 5
OUTPUT_CSV = "linkedin_jobs_international.csv"

COUNTRIES = [
    "Canada", "France", "Germany", "Tunisia", "Spain", "Italy",
    "United States", "United Kingdom", "India", "Australia"
]

MOTS_CLES_METIERS = [
    "Data Scientist", "Data Analyst", "Analyste", "Développeur Python",
    "Machine Learning", "Intelligence Artificielle", "Engineer IA",
    "Data Engineer", "Data Science", "Business Intelligence", "Big Data",
    "Data Architect", "Data Manager", "Data Consultant", "Cloud Engineer",
    "DataOps", "MLOps", "Statisticien", "Quantitative Analyst",
    "Data Visualization", "ETL Developer", "Data Warehouse", "Data Mining"
]

MOTS_EXCLUS = ["stage", "intern", "internship", "alternance", "apprentissage", "trainee"]

# ===========================
# SETUP SELENIUM
# ===========================
options = Options()
options.add_argument("--start-maximized")
driver = webdriver.Chrome(options=options)

# ===========================
# CONNEXION MANUELLE
# ===========================
driver.get("https://www.linkedin.com/login")
print("➡️ Connecte-toi manuellement à LinkedIn.")
input("Appuie sur Entrée une fois connecté et la page d'accueil chargée...")

# ===========================
# FONCTIONS
# ===========================
def linkedin_search_url(query, location, start=0):
    return f"https://www.linkedin.com/jobs/search/?keywords={query}&location={location}&start={start}"

def titre_contient_mot_cle(title, keywords):
    return any(k.lower() in title.lower() for k in keywords)

def titre_contient_mot_exclu(title, mots_exclus):
    return any(k.lower() in title.lower() for k in mots_exclus)

def scrape_country_jobs(country, max_jobs=0):
    jobs = []
    start = 0
    total_filtered = 0

    while True:
        url = linkedin_search_url(SEARCH_QUERY, country, start)
        driver.get(url)
        time.sleep(WAIT)

        # Scroll dynamique complet
        last_height = driver.execute_script("return document.body.scrollHeight")
        while True:
            driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(2)
            new_height = driver.execute_script("return document.body.scrollHeight")
            if new_height == last_height:
                break
            last_height = new_height

        # Récupération des cartes
        job_cards = driver.find_elements(By.CSS_SELECTOR, "div.job-card-container")
        if not job_cards:
            print(f"🚩 Plus d'offres pour {country}.")
            break

        for card in job_cards:
            try:
                title_elem = card.find_element(By.CSS_SELECTOR, "a.job-card-container__link, a.job-card-list__title--link")
                company_elem = card.find_element(By.CSS_SELECTOR, ".artdeco-entity-lockup__subtitle span")
                location_elem = card.find_element(By.CSS_SELECTOR, ".job-card-container__metadata-wrapper li span")
                title = title_elem.text.strip()
                company = company_elem.text.strip()
                location = location_elem.text.strip()
                link = title_elem.get_attribute("href")

                # Date d'annonce
                try:
                    date_elem = card.find_element(By.CSS_SELECTOR, "li.job-card-container__footer-item time")
                    date_posted = date_elem.text.strip()
                except:
                    date_posted = "N/A"

                if titre_contient_mot_exclu(title, MOTS_EXCLUS):
                    continue
                if not titre_contient_mot_cle(title, MOTS_CLES_METIERS):
                    continue

                job = {
                    "title": title,
                    "company": company,
                    "location": location,
                    "country": country,
                    "date_posted": date_posted,
                    "url": link
                }

                if job not in jobs:
                    jobs.append(job)
                    total_filtered += 1

                if max_jobs > 0 and total_filtered >= max_jobs:
                    return jobs

            except Exception as e:
                print(f"⚠️ Erreur: {e}")

        # Pagination
        start += 25
        time.sleep(2)

    return jobs

# ===========================
# SCRAPING INTERNATIONAL
# ===========================
all_jobs = []

for idx, country in enumerate(COUNTRIES, start=1):
    print(f"\n🌍 Scraping pour {country} ({idx}/{len(COUNTRIES)})...")
    jobs_country = scrape_country_jobs(country, MAX_JOBS_PER_COUNTRY)
    all_jobs.extend(jobs_country)
    print(f"✅ {len(jobs_country)} offres filtrées pour {country}")
    time.sleep(5)  # pause entre pays pour éviter détection bot

# Sauvegarde CSV
df = pd.DataFrame(all_jobs)
df.to_csv(OUTPUT_CSV, index=False, encoding="utf-8-sig")
print(f"\n🌐 Scraping terminé. Total offres filtrées : {len(df)}")
print(f"📁 Exporté vers : {OUTPUT_CSV}")

driver.quit()

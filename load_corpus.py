import os
import pandas as pd

DATA_PATH = "data/job_postings.csv"
HF_URL = "hf://datasets/xanderios/linkedin-job-postings/job_postings.csv"
MIN_CHARS = 200  # on enlève les annonces trop courtes

# 1. Télécharger le corpus une seule fois, puis le garder dans data/
if not os.path.exists(DATA_PATH):
    os.makedirs("data", exist_ok=True)
    print("Downloading corpus from Hugging Face...")
    pd.read_csv(HF_URL).to_csv(DATA_PATH, index=False)

# 2. Charger le tableau complet
ds = pd.read_csv(DATA_PATH)

# 3. Nettoyer : enlever les descriptions vides, trop courtes ou en double
ds = ds.dropna(subset=["description"])
ds = ds[ds["description"].str.len() >= MIN_CHARS]
ds = ds.drop_duplicates(subset=["description"]).reset_index(drop=True)

# 4. La liste des textes à chercher
documents = ds["description"].tolist()

# 5. Les 3 statistiques
n_docs = len(documents)
n_tokens = sum(len(doc.split()) for doc in documents)
avg_tokens = round(n_tokens / n_docs)

print(f"Loaded {n_docs} documents")
print(f"{n_docs} documents, {n_tokens} tokens, {avg_tokens} tokens/doc on average")

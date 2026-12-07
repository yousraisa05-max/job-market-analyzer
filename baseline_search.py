import sys
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from load_corpus import documents, ds

TOP_K = 5

# 1. Récupérer la requête tapée dans le terminal
if len(sys.argv) < 2:
    print('Usage: python baseline_search.py "your query"')
    sys.exit(1)
query = " ".join(sys.argv[1:])

# 2. Fit : transformer toutes les annonces en vecteurs TF-IDF
vectorizer = TfidfVectorizer()
doc_vectors = vectorizer.fit_transform(documents)

# 3. Transformer la requête avec le MEME vectoriseur
query_vector = vectorizer.transform([query])

# 4. Similarité cosinus entre la requête et chaque annonce, puis classement
scores = cosine_similarity(query_vector, doc_vectors)[0]
best = scores.argsort()[::-1][:TOP_K]

# 5. Afficher les résultats, avec le titre récupéré dans ds
print(f'Query: "{query}"\n')
for rank, i in enumerate(best, start=1):
    title = ds.loc[i, "title"]
    snippet = documents[i][:150].replace("\n", " ")
    print(f"{rank}. (score {scores[i]:.3f}) {title} - {snippet}...\n")

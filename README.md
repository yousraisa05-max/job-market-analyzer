# The Job Market Analyzer

A search tool that finds the most relevant job postings for a query or a candidate profile, starting with a TF-IDF baseline and moving to semantic search and RAG.

## Corpus
- Source: [xanderios/linkedin-job-postings on Hugging Face](https://huggingface.co/datasets/xanderios/linkedin-job-postings)
- Size: ~30,000 job postings after cleaning (33,246 raw, English, MIT licence)
- Why I chose it: I am looking for an apprenticeship myself, so a job search tool is useful to me. The postings have full English descriptions plus metadata (title, company, salary, location).

## Setup
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
brew install ollama && brew services start ollama
ollama pull qwen2.5:1.5b
python load_corpus.py          # downloads the corpus into data/ and prints statistics
python baseline_search.py "python machine learning engineer"
python llm_check.py
```

## Week 1 Progress
This week I set up a GitHub repository with a virtual environment, a .gitignore and a requirements.txt. I chose a corpus of LinkedIn job postings from Hugging Face; after removing empty, very short and duplicate descriptions, it contains 30,009 documents with about 509 tokens per document on average. My first dataset was mostly in Danish, so I replaced it with this English one. I built a TF-IDF search baseline: it works well for "python machine learning engineer" but fails for "work from home", because it does not know that this means "remote". I also ran Qwen 2.5 (1.5B) locally with Ollama from Python; one issue was that `python` and `ollama` were not found on my Mac ("zsh: command not found"), so I used `python3` and installed Ollama with Homebrew.

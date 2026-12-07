# The Job Market Analyzer

A search tool that finds the most relevant job postings for a query or a candidate profile, starting with a TF-IDF baseline and moving to semantic search and RAG.

## Corpus
- Source: [xanderios/linkedin-job-postings on Hugging Face](https://huggingface.co/datasets/xanderios/linkedin-job-postings)
- Size: ~33,000 job postings (English, MIT licence)
- Why I chose it: I am looking for an apprenticeship myself, so a job search tool is useful to me. The postings have full English descriptions plus metadata (title, company, salary, location).

## Setup
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Week 1 Progress
(to be completed)

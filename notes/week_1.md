# Week 1 Notes

## TF-IDF baseline: test queries (to reuse in Week 6)

### Good query: "python machine learning engineer"
- Top results: Machine Learning Engineer (score 0.581), Data Scientist (0.468), Machine Learning Engineer, entry level (0.425), Python Developer with Data Analysis (0.370).
- Works well because the query words appear literally in the relevant postings.
- One weak result: "Mentor - Machine Learning Career Track" (0.387) is a teaching job, not an engineering job. TF-IDF counts words, it does not understand the role.

### Bad query: "work from home"
- Top results are all hospital jobs ("Home Hospital" coordinators, "Home Study Social Worker", scores 0.298 to 0.340).
- "work" and "from" are very common, so only "home" really counts.
- TF-IDF does not know that "work from home" means "remote", so it misses the real remote jobs.
- Expected improvement with semantic search (Week 5).

## Time capsule (LLM without RAG)
(to be completed)

**Question:** In the LinkedIn job postings, what are the main tasks of the 'Administrative Coordinator, Evenings' job at the MGH Home Hospital team?

**Answer (qwen2.5:1.5b, no RAG):**

Unfortunately, I don't have the specific details of the job postings for the MGH Home Hospital team on LinkedIn. Without access to the actual job description, I can only speculate based on general administrative coordinator positions found on the job listing platform.

Typically, an Administrative Coordinator's duties can include:

- Assisting with scheduling and coordinating appointments
- Managing office supplies and maintaining inventory
- Handling correspondence and responding to inquiries
- Supporting staff meetings and other team activities
- Assisting with patient information and record-keeping
- Providing administrative support to hospital staff
- Possibly managing the hospital's social media presence
- Participating in hospital-wide initiatives

If you have access to the LinkedIn job posting, you can check for those keywords and phrases, such as "scheduling," "correspondence," "office supplies," "patient information," or "corporate social media," to identify more specific duties related to the MGH Home Hospital team.

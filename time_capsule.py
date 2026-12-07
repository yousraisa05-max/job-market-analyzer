import ollama

question = ("In the LinkedIn job postings, what are the main tasks of the "
            "'Administrative Coordinator, Evenings' job at the MGH Home Hospital team?")

response = ollama.chat(
    model="qwen2.5:1.5b",
    messages=[{"role": "user", "content": question}],
)
answer = response["message"]["content"]
print(answer)

with open("notes/week_1.md", "a") as f:
    f.write(f"\n**Question:** {question}\n\n**Answer (qwen2.5:1.5b, no RAG):**\n\n{answer}\n")

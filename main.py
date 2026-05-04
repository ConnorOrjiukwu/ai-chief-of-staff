from multiprocessing import context
import os
import numpy as np
import textwrap
from dotenv import load_dotenv
from openai import OpenAI
from sentence_transformers import SentenceTransformer

# Load environment variables
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Load embedding model
embed_model = SentenceTransformer('all-MiniLM-L6-v2')

# ------------------------
# DOCUMENT HANDLING
# ------------------------

def load_documents(folder="docs"):
    docs = []
    for file in os.listdir(folder):
        with open(os.path.join(folder, file), "r", encoding="utf-8") as f:
            docs.append(f.read())
    return docs

def chunk_text(text, size=300):
    return textwrap.wrap(text, width=size, break_long_words=False)

def prepare_chunks(docs):
    chunks = []
    for doc in docs:
        chunks.extend(chunk_text(doc))
    return chunks

# ------------------------
# EMBEDDINGS + RETRIEVAL
# ------------------------

def embed_chunks(chunks):
    return embed_model.encode(chunks)

def retrieve_relevant_chunks(question, chunks, embeddings, top_k=3):
    q_emb = embed_model.encode([question])[0]
    scores = np.dot(embeddings, q_emb)
    top_indices = np.argsort(scores)[-top_k:]
    return [chunks[i] for i in top_indices]

# ------------------------
# LLM CALLS
# ------------------------

def generate_brief(context, question):
    prompt = f"""
You are an AI Chief of Staff supporting a senior executive.

Your role is to synthesise information into clear, structured, decision-ready outputs.

Context:
{context}

Question:
{question}

Instructions:
- Be concise and structured
- Only use information from the context
- Avoid speculation

Output format:

Summary:
(2–3 sentences)

Key Insights:
- bullet points

Risks:
- bullet points

Recommendations:
- bullet points
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3
    )

    return response.choices[0].message.content


def validate_output(context, output):
    prompt = f"""
You are a critical reviewer.

Evaluate whether the briefing is supported by the provided context.

Context:
{context}

Briefing:
{output}

Return:

Supported Points:
- bullet points

Potential Issues:
- unsupported or weak claims

Suggestions:
- how to improve reliability
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2
    )

    return response.choices[0].message.content

# ------------------------
# MAIN LOOP
# ------------------------

def main():
    print("Loading documents...")
    docs = load_documents()
    chunks = prepare_chunks(docs)
    embeddings = embed_chunks(chunks)

    print("System ready.\n")

    while True:
        question = input("Enter your question (or 'exit'): ")

        if question.lower() == "exit":
            break

        # Retrieve relevant context
        relevant_chunks = retrieve_relevant_chunks(question, chunks, embeddings)
        context = "\n\n".join(relevant_chunks)

        # Generate briefing (with fallback)
        try:
            brief = generate_brief(context, question)
        except Exception as e:
            print("\nAPI error, using fallback output.\n")
            with open("saved_output.txt", "r", encoding="utf-8") as f:
                brief = f.read()

        print("\n=== EXECUTIVE BRIEF ===\n")
        print(brief.replace("**", ""))

        # Validate output
        validation = validate_output(context, brief)

        print("\n=== VALIDATION ===\n")
        print(validation)
        print("\n" + "="*50 + "\n")

        print("\n=== SOURCES USED ===\n")
        for i, chunk in enumerate(relevant_chunks):
            print(f"[Chunk {i+1}]: {chunk[:150]}...\n")

if __name__ == "__main__":
    main()
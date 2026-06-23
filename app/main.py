from llm_client import ask_llm
from prompts import build_analysis_prompt
from pypdf import PdfReader
from text_chunker import chunk_text
from embedding import generate_embedding
from vector_store import store_chunks
from vector_store import search_chunks

reader = PdfReader("c:\\Users\\HP\\Downloads\\978-3-031-21448-6.pdf")
text = ""
for page in reader.pages:
    text += page.extract_text()
chunks = chunk_text(text)
vectors = generate_embedding(chunks)
store_chunks(chunks, vectors)

query = "what is this document about?"
query_embedding = generate_embedding(query)

retrieved_chunks = search_chunks(query_embedding)

context = "\n".join(retrieved_chunks)

prompt = f"""
answer the question based on the following context:
context:
{context}

query:
{query}
"""

response = ask_llm(prompt)
print(response)


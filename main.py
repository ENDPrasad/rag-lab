from dotenv import load_dotenv

from app.embeddings.minilm import (
    MiniLMEmbedding
)

from app.vectordb.qdrant_store import (
    QdrantStore
)

from app.llm.groq_llm import (
    GroqLLM
)

from app.ingestion.pipeline import (
    IngestionPipeline
)

from app.loaders.pdf_loader import (
    load_pdf
)

from app.retrieval.retriever import (
    retrieve
)

load_dotenv()

text = load_pdf(
    "data/sample.pdf"
)

pipeline = IngestionPipeline()

vector_store = pipeline.ingest(
    text=text,
    embedding_provider=
    MiniLMEmbedding(),
    vector_store_provider=
    QdrantStore(),
    chunk_size=500,
    overlap=50,
)

question = input(
    "Ask a question: "
)

results = retrieve(
    vector_store,
    question,
)

context = "\n\n".join(
    r.page_content
    for r in results
)

llm = GroqLLM().get_llm()

prompt = f"""
Answer ONLY using the context.

Context:
{context}

Question:
{question}
"""

response = llm.invoke(
    prompt
)

print(response.content)
from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_core.vectorstores import InMemoryVectorStore
from load import load_pdf
from chunk import split_text

load_dotenv()

def build_vector_store(chunks):
    embeddings = GoogleGenerativeAIEmbeddings(
        model="models/gemini-embedding-001"
    )

    vector_store = InMemoryVectorStore.from_texts(
        texts=[chunk.page_content for chunk in chunks],
        embedding=embeddings,
    )

    return vector_store


if __name__ == "__main__":
    chunks = split_text(load_pdf(
        "/Users/saroj/Documents/python- excel & rag/sample pdf/employee_policy_rulebook_sample.pdf"
    ))

    store = build_vector_store(chunks)

    print("Vector store created successfully!")
    print(store)

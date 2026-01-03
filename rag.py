import chromadb
from chromadb.utils import embedding_functions

client = chromadb.Client()

embedding_function = embedding_functions.DefaultEmbeddingFunction()

collection = client.get_or_create_collection(
    name = "fitness_knowledge",
    embedding_function = embedding_function
)

def load_knowledge():
    if collection.count() > 0:
        return
    
    with open("data/knowledge.txt", "r", encoding = "utf-8") as f:
        docs = f.read().splitlines()
        
    for i, doc in enumerate(docs):
        collection.add(
            documents = [doc],
            ids = [f"doc_{i}"]
        )
        
def retrieve_context(query, k=5):
    results = collection.query(
        query_texts = [query],
        n_results = k
    )
    
    return "\n".join(results["documents"][0])
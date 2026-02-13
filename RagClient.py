import configparser

from langchain_ollama import OllamaLLM

class RagClient:
    def __init__(self, db_client):
        self.db_client = db_client

    def rag_pipeline(self, query_text):
        # Step 1: Retrieve relevant documents from db
        retrieved_docs, metadata = self.db_client.query(query_text, "cat-facts")
        context = " ".join(retrieved_docs[0]) if retrieved_docs else "No relevant documents found."

        # Step 2: Send the query along with the context to Ollama
        augmented_prompt = f"Context: {context}\n\nQuestion: {query_text}\nAnswer:"
        print("######## Augmented Prompt ########")
        print(augmented_prompt)

        llm = OllamaLLM(model="llama3.2")
        return llm.invoke(augmented_prompt)
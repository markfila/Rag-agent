from ChromaDBClient import ChromaDBClient
from RagClient import RagClient

db = ChromaDBClient()
rag_client = RagClient(db)
query = "What is the best cat?"  # Change the query as needed
response = rag_client.rag_pipeline(query)
print("######## Response from LLM ########\n", response)
import configparser
import os

import chromadb

chroma_client = chromadb.PersistentClient(path=os.path.join(os.getcwd(), "chroma_db"))
ids = []

with open('cat-facts.txt', 'r', encoding="utf8") as file:
    dataset = file.readlines()

for i in range(dataset.__len__()):
    ids.append("id".join(str(i + 1)))

col_exists = True
try:
    coll = chroma_client.get_collection("cat-facts")
except:
    col_exists = False

if col_exists:
    chroma_client.delete_collection("cat-facts")

collection = chroma_client.get_or_create_collection(
    name="cat-facts",
    metadata={"description": "A collection cat facts"}
)

collection.add(
    documents=dataset,
    ids=ids
)




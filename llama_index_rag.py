import  Streamlit as st 
import os
from llama_index.core import SimpleDirectoryReader, VectorStoreIndex,get_response_synthesizer
from llama_index.embeddings.openai import OpenAIEmbeddings
from llama_index.llms.openai import OpenAI

#load dataset
def load_dataset(data):
    if os.path.exists(output_dir):
        raise FileNotFoundError
    else:
        documents = SimpleDirectoryReader(output_dir).load_data()
#load embeedings   
def load_embeddings():
    embedding = OpenAIEmbeddings(model = "text-embedding-3-large")
    llm = OpenAI("gpt-4-o")

#chunks to vectorstores    
def load_to_vectorstores(documents):
    index = VectorStoreIndex.from_documents(document, embeded_model = embeddings)
    
#retrieve    
def retrieve(index, query):
    retriever = index.retriver()
    retrived_node = retriever.retrieve(query)

# response synthesizer and query engine   
def get_response(llm):
     response_synthesizer = get_response_synthesizer(llm = llm)
     query_engine = retriever.as_query_engine(llm = llm, response_synthesizer = response_synthesizer)
     

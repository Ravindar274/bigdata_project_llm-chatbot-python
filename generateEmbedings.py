import streamlit as st
from langchain_neo4j import Neo4jVector
from llm import embeddings
from graph import graph

Neo4jVector.from_existing_graph(
    embeddings,
    graph=graph,
    index_name="moviePlots",
    node_label="Movie",
    text_node_properties=["plot"],
    embedding_node_property="plotEmbedding",
)
print("Done!")

from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings

def get_retriever():

    mock_precedents = [
        "Standard limitation of liability is capped at 100% of the total contract value.",
        "Indemnity clauses must explicitly cover third-party intellectual property claims.",
        "Data breach notifications must occur within 48 hours of discovery.",
        "Software bugs are subject to a 90-day warranty period, not unlimited liability.",
        "Governing law must always be the State of Delaware."
    ]
    
    print("Initializing FAISS Vector Store...")
    vectorstore = FAISS.from_texts(
        mock_precedents,
        embedding=OpenAIEmbeddings()
    )
    
    return vectorstore.as_retriever(search_kwargs={"k": 3})
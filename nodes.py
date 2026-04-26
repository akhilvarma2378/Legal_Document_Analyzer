from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from state import LegalReviewState
from vector_store import get_retriever

llm = ChatOpenAI(temperature=0, model="gpt-4o-mini")
retriever = get_retriever()

def extract_clauses(state: LegalReviewState):
    """Breaks the contract text down into manageable clauses."""
    print("--- NODE: Extracting Clauses ---")
    contract = state["contract_text"]
    
    clauses = [c.strip() for c in contract.split("\n\n") if c.strip()]
    
    return {"extracted_clauses": clauses}

def retrieve_precedents(state: LegalReviewState):
    """RAG Step: Fetches relevant legal precedents based on the user's query."""
    print("--- NODE: Retrieving Precedents ---")
    query = state.get("user_query", "What are the standard terms and risks for this contract?")
    
    docs = retriever.invoke(query)
    return {"retrieved_precedents": docs}

def analyze_risks(state: LegalReviewState):
    """LLM Step: Compares the current contract against retrieved precedents."""
    print("--- NODE: Analyzing Risks ---")
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are an expert legal AI assistant. Compare the provided contract clauses against the established legal precedents. Identify any risks, discrepancies, or missing protections. Be clear and concise."),
        ("user", "CONTRACT CLAUSES:\n{clauses}\n\nLEGAL PRECEDENTS:\n{precedents}")
    ])
    
    chain = prompt | llm
    
    
    precedent_text = "\n".join([f"- {doc.page_content}" for doc in state["retrieved_precedents"]])
    clauses_text = "\n".join([f"- {clause}" for clause in state["extracted_clauses"]])
    
 
    result = chain.invoke({
        "clauses": clauses_text,
        "precedents": precedent_text
    })
    
    return {"identified_risks": [result.content]}

def generate_report(state: LegalReviewState):
    """Compiles the final state data into a clean report format."""
    print("--- NODE: Generating Final Report ---")
    
    report = "### ⚖️ Legal Review Report\n\n"
    
    report += "**Original Clauses Analyzed:**\n"
    for clause in state["extracted_clauses"]:
         report += f"- {clause}\n"
    report += "\n"
    
    report += "**Identified Risks & Recommendations:**\n"
    for risk in state["identified_risks"]:
        report += f"{risk}\n"
        
    return {"final_report": report}
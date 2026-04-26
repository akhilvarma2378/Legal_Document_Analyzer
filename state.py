from typing import TypedDict, List
from langchain_core.documents import Document

class LegalReviewState(TypedDict):
    contract_text: str
    user_query: str
    extracted_clauses: List[str]
    retrieved_precedents: List[Document]
    identified_risks: List[str]
    final_report: str
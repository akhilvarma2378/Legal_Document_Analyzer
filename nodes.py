"""
Graph nodes — each function receives and returns GraphState.

"""

from __future__ import annotations

import json
from typing import Any

from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langchain_openai import ChatOpenAI


def get_llm(temperature: float = 0.0):
    return ChatOpenAI(
        model="gpt-4o",        
        temperature=temperature,
    )



# NODE 1 — Document intake

INTAKE_SYSTEM_PROMPT = """\
You are a legal document parser.  Given raw contract text, extract:
1. contract_type (NDA | MSA | SaaS | Employment | Licensing | Other)
2. parties involved (list of names / entities)
3. effective_date
4. governing_law
5. a plain-English summary (3-4 sentences)

Respond ONLY with valid JSON matching this schema:
{{
  "contract_type": "...",
  "parties": ["..."],
  "effective_date": "...",
  "governing_law": "...",
  "summary": "..."
}}
"""


def intake_node(state: GraphState) -> dict[str, Any]:
    """Parse the uploaded contract and populate metadata."""

    llm = get_llm()
    messages = [
        SystemMessage(content=INTAKE_SYSTEM),
        HumanMessage(content=f"Contract text:\n\n{state['contract_text'][:8000]}"),
    ]
    response = llm.invoke(messages)

    try:
        metadata = json.loads(response.content)
    except json.JSONDecodeError:
        metadata = {
            "contract_type": "Unknown",
            "parties": [],
            "effective_date": "Unknown",
            "governing_law": "Unknown",
            "summary": response.content,
        }

    return {
        "contract_metadata": metadata,
        "messages": [
            AIMessage(content=f"Document parsed. Type: {metadata.get('contract_type', 'Unknown')}. "
                      f"Parties: {', '.join(metadata.get('parties', []))}.")
        ],
    }
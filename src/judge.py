import json
from typing import Callable

JUDGE_PROMPT = """You are a strict faithfulness evaluator for a government schemes RAG system.
Read the CONTEXT and the ANSWER.
Is every factual claim in the ANSWER directly supported by the CONTEXT?
Output ONLY valid JSON: {{"label": "FAITHFUL" | "UNFAITHFUL", "reason": "one short sentence"}}

CONTEXT:
{context}

ANSWER:
{answer}
"""

def judge_faithfulness(context: str, answer: str, llm_fn: Callable[[str], str]) -> dict:
    prompt = JUDGE_PROMPT.format(context=context, answer=answer)
    raw = llm_fn(prompt).strip()
    try:
        start = raw.find("{")
        end = raw.rfind("}") + 1
        parsed = json.loads(raw[start:end])
        label = parsed.get("label", "UNFAITHFUL").upper()
        if label not in ("FAITHFUL", "UNFAITHFUL"):
            label = "UNFAITHFUL"
        return {"label": label, "reason": parsed.get("reason", "")}
    except Exception:
        return {"label": "UNFAITHFUL", "reason": "Failed to parse judge JSON"}

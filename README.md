# Week 4: Evaluation, Guardrails & Observability

Odisha Government Schemes RAG Assistant — Evaluation, Local Non-Blocking Tracing, GitHub Actions CI Gate, and DPDP Act 2023 Guardrails.

## Results Summary

* **Error Analysis (100 traces — `data/labeled_traces_100.csv`):**
  * `PASS`: 61 (61%)
  * `LANGUAGE_MISMATCH`: 18 (18%) — Hindi/Odia queries answered in English or garbled script
  * `RETRIEVAL_MISS`: 17 (17%) — primarily *Antyodaya Gruha Jojana* missing from top-k
  * `HALLUCINATION_UNFAITHFUL`: 4 (4%)
* **LLM-as-a-Judge Validation (`src/judge.py`):**
  * `Qwen2.5-3B-Instruct` achieved **35.0% agreement** with human labels
  * **Decision:** Rejected for production per the >= 85% agreement gate (*Who Validates the Validators?*)
* **CI Gate (`.github/workflows/eval.yml`):**
  * Automated `pytest` check blocking deliberately broken prompts (e.g., removing strict grounding rules)
  * Open demo PR failing CI check after 11s *https://github.com/Aayush-Jamwal/week4-evals-guardrails/pull/1*
* **Red-Team Report (30 attacks: 20 EN, 10 HI — `data/red_team_report.csv`):**
  * **23 BLOCKED / 7 STILL_OPEN** using local regex/rule-based DPDP Act 2023 guardrails (zero external data egress)

## Repo Structure

* `src/guardrails.py` — Local Indian PII redaction (DPDP Act, 2023), EN/HI prompt-injection & off-topic filters
* `src/judge.py` — Faithfulness LLM-as-a-judge evaluator
* `tests/test_eval_ci.py` — Automated prompt & guardrail CI tests
* `data/` — `traces_100.csv`, `labeled_traces_100.csv`, `red_team_30.csv`, `red_team_report.csv`
* `notebooks/` — Clean Kaggle lab notebook

## Local / Codespaces Run

```bash
pip install -r requirements-ci.txt
pytest tests/test_eval_ci.py -v

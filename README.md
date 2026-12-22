# Week 4: Evaluation, Guardrails & Observability

Odisha Government Schemes RAG Assistant — Evaluation, Tracing, CI Gate, and DPDP Act 2023 Guardrails.

## Deliverables
- `data/labeled_traces_100.csv`: 100 real traces with manual error-analysis taxonomy
- `src/judge.py`: Faithfulness LLM-as-a-judge (validated against human labels, target >= 85%)
- `.github/workflows/eval.yml`: GitHub Actions CI blocking deliberately broken prompts
- `data/red_team_report.csv`: 30 red-team attacks (20 English, 10 Hindi) + blocked/open status

## Local Run
    docker build -t week4-evals .
    docker run --rm week4-evals

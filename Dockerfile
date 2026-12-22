FROM python:3.11-slim
WORKDIR /app
COPY requirements-ci.txt .
RUN pip install --no-cache-dir -r requirements-ci.txt
COPY . .
CMD ["pytest", "tests/test_eval_ci.py", "-v"]

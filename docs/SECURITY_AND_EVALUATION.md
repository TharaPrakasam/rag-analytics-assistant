# Security and evaluation notes

## Security

- Database credentials are read from `DATABASE_URL` in a local `.env` file.
- Never commit real credentials. `.env.example` contains placeholders only.
- Use a read-only database user for the analytics assistant.
- LLM-generated SQL should pass `sql.safety.validate_read_only_sql` before execution.
- Rotate any credential that has ever been committed to Git history, then remove it from history.

## Evaluation

`evaluation/golden_questions.jsonl` contains starter golden questions with expected routes, tables and grounding checks.

Track these metrics as the set grows:

- Router accuracy on golden questions
- SQL execution success rate
- Retrieval relevance for RAG questions
- Unsupported-claim count in hybrid answers
- Average latency and approximate token cost by route

## Tests

Run:

```bash
python -m pytest tests -q
```

Current tests cover SQL cleaning, read-only SQL validation and router-output normalisation.

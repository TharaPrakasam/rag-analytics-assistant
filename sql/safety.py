import re

_FORBIDDEN = {
    "insert",
    "update",
    "delete",
    "drop",
    "alter",
    "truncate",
    "create",
    "grant",
    "revoke",
    "replace",
}


def clean_sql(sql: str) -> str:
    """Remove Markdown fences and surrounding whitespace from generated SQL."""
    cleaned = sql.strip()
    cleaned = re.sub(r"^```(?:sql)?\s*", "", cleaned, flags=re.IGNORECASE)
    cleaned = re.sub(r"\s*```$", "", cleaned)
    return cleaned.strip().rstrip(";").strip()


def validate_read_only_sql(sql: str) -> str:
    """Return cleaned SQL if it is a single read-only SELECT statement.

    This is a defence-in-depth check for LLM-generated SQL. The database user
    should also be read-only.
    """
    cleaned = clean_sql(sql)
    if not cleaned:
        raise ValueError("Generated SQL is empty")
    if ";" in cleaned:
        raise ValueError("Multiple SQL statements are not allowed")

    lowered = cleaned.lower()
    if not (lowered.startswith("select ") or lowered.startswith("with ")):
        raise ValueError("Only SELECT queries are allowed")

    words = set(re.findall(r"[a-z_]+", lowered))
    forbidden = words & _FORBIDDEN
    if forbidden:
        raise ValueError(f"Forbidden SQL keyword(s): {', '.join(sorted(forbidden))}")

    return cleaned

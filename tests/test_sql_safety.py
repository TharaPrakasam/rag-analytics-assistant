import pytest

from sql.safety import clean_sql, validate_read_only_sql


def test_clean_sql_removes_markdown_fence():
    assert clean_sql("```sql\nSELECT 1;\n```") == "SELECT 1"


def test_validate_allows_select():
    assert validate_read_only_sql("SELECT COUNT(*) FROM orders") == (
        "SELECT COUNT(*) FROM orders"
    )


def test_validate_allows_cte_select():
    sql = "WITH delivered AS (SELECT * FROM orders) SELECT * FROM delivered"
    assert validate_read_only_sql(sql) == sql


@pytest.mark.parametrize(
    "sql",
    [
        "DELETE FROM orders",
        "UPDATE orders SET status = 'x'",
        "DROP TABLE orders",
        "SELECT 1; DELETE FROM orders",
        "",
    ],
)
def test_validate_rejects_unsafe_sql(sql):
    with pytest.raises(ValueError):
        validate_read_only_sql(sql)

from src import cost


def test_price_table_has_models():
    assert "claude-opus-4-8" in cost.PRICE_TABLE
    assert cost.PRICE_TABLE["claude-opus-4-8"] == (5.00, 25.00)


def test_line_item_cost_math():
    item = cost.LineItem("x", "claude-opus-4-8", 1_000_000, 1_000_000)
    assert abs(item.cost_usd - (5.00 + 25.00)) < 1e-6


def test_totals_positive():
    tin, tout = cost.total_tokens()
    assert tin > 0 and tout > 0
    assert cost.total_cost() > 0


def test_markdown_table_renders():
    md = cost.markdown_table()
    assert "Grand total" in md
    assert "$" in md

from sqlsafe.checker import is_select


def test_accepts_select():
    assert is_select("SELECT * FROM sales.orders")


def test_ignores_case_and_spaces():
    assert is_select("   select 1")


def test_rejects_delete():
    assert not is_select("DELETE FROM sales.orders")




def test_broken_on_purpose():
    assert is_select("DELETE FROM sales.orders")

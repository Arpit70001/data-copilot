def is_select(sql: str) -> bool:
	"""Return True if the SQL text starts with SELECT."""
	return sql.strip().upper().startswith("SELECT")

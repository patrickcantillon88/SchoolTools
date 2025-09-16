def present_rate(present: int, total: int) -> float:
    if total <= 0 or present < 0 or present > total:
        raise ValueError("invalid counts")
    return (present / total) * 100.0

def present_rate(present, total):
    if total <= 0:
        raise ValueError("Total must be positive")
    return (present / total) * 100

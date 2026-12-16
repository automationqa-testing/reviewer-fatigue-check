"""Small price helpers used to check the Reviewer Fatigue metric."""


def discount(total: float, member: bool) -> float:
    if total <= 0:
        return 0.0
    if member:
        if total > 100:
            return total * 0.85
        return total * 0.95
    return total


def shipping(total: float, country: str) -> float:
    if country == "IN":
        return 0.0 if total > 50 else 5.0
    return 15.0

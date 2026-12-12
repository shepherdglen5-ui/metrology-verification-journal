from datetime import date


def verification_status(next_verification: date | None, today: date) -> str:
    """Return the verification status for a measuring instrument."""
    if next_verification is None:
        return "Нет данных"
    if next_verification < today:
        return "Просрочено"
    return "Действует"


if __name__ == "__main__":
    sample_date = date(2026, 12, 21)
    print(verification_status(sample_date, date(2026, 12, 12)))

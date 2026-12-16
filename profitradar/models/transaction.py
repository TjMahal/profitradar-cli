import datetime


class Transaction:
    """Base class for money records: every one has a date and an amount."""

    def __init__(self, transaction_date=None):
        self.date = transaction_date

    @property
    def date(self):
        return self._date

    @date.setter
    def date(self, value):
        if value is None:
            value = datetime.date.today()
        elif isinstance(value, str):
            try:
                value = datetime.date.fromisoformat(value)
            except ValueError:
                raise ValueError("Date must look like 2026-12-15")
        elif not isinstance(value, datetime.date):
            raise ValueError("Invalid date")
        self._date = value

    @property
    def amount(self):
        raise NotImplementedError("Child classes must provide an amount")

    def describe(self):
        return f"{self._date} | KSh {self.amount:,.0f}"

    def __str__(self):
        return self.describe()
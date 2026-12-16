from profitradar.models.transaction import Transaction
from profitradar.validators import positive_number


class Expense(Transaction):

    def __init__(self, category, amount, transaction_date=None, note=""):
        super().__init__(transaction_date)
        self.category = category
        self.amount = amount
        self.note = note

    @property
    def category(self):
        return self._category

    @category.setter
    def category(self, value):
        value = str(value).strip()
        if not value:
            raise ValueError("Category cannot be empty")
        self._category = value

    @property
    def amount(self):
        return self._amount

    @amount.setter
    def amount(self, value):
        self._amount = positive_number(value, "Amount")

    @property
    def note(self):
        return self._note

    @note.setter
    def note(self, value):
        self._note = str(value).strip()

    def describe(self):
        text = f"{super().describe()} | {self._category}"
        if self._note:
            text += f" ({self._note})"
        return text

        def to_dict(self):
        return {
            "date": self.date.isoformat(),
            "category": self._category,
            "amount": self._amount,
            "note": self._note,
        }
    
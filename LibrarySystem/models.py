from datetime import date, timedelta


class Book:
    def __init__(self, book_id, title, author, category, year, status="Tersedia"):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.category = category
        self.year = year
        self.status = status

    def to_dict(self):
        return {
            "book_id": self.book_id,
            "title": self.title,
            "author": self.author,
            "category": self.category,
            "year": self.year,
            "status": self.status
        }

    @classmethod
    def from_dict(cls, data):
        return cls(**data)


class Member:
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name

    def to_dict(self):
        return {
            "member_id": self.member_id,
            "name": self.name
        }

    @classmethod
    def from_dict(cls, data):
        return cls(**data)


class Loan:
    def __init__(self, loan_id, book_id, member_id,
                 loan_date, due_date, return_date=None):
        self.loan_id = loan_id
        self.book_id = book_id
        self.member_id = member_id
        self.loan_date = loan_date
        self.due_date = due_date
        self.return_date = return_date

    @classmethod
    def create(cls, loan_id, book_id, member_id):
        today = date.today()

        return cls(
            loan_id,
            book_id,
            member_id,
            today.isoformat(),
            (today + timedelta(days=7)).isoformat()
        )

    def calculate_fine(self):
        if self.return_date:
            end_date = date.fromisoformat(self.return_date)
        else:
            end_date = date.today()

        due = date.fromisoformat(self.due_date)
        late_days = max(0, (end_date - due).days)

        return late_days * 1000

    def to_dict(self):
        return {
            "loan_id": self.loan_id,
            "book_id": self.book_id,
            "member_id": self.member_id,
            "loan_date": self.loan_date,
            "due_date": self.due_date,
            "return_date": self.return_date
        }

    @classmethod
    def from_dict(cls, data):
        return cls(**data)

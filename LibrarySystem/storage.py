import json
import os

from models import Book, Member, Loan


class Storage:
    def __init__(self, filename="library.json"):
        self.filename = filename

    def load_data(self):
        if not os.path.exists(self.filename):
            return {
                "books": [],
                "members": [],
                "loans": []
            }

        try:
            with open(self.filename, "r", encoding="utf-8") as file:
                data = json.load(file)

            return {
                "books": [Book.from_dict(x) for x in data.get("books", [])],
                "members": [Member.from_dict(x) for x in data.get("members", [])],
                "loans": [Loan.from_dict(x) for x in data.get("loans", [])]
            }

        except (json.JSONDecodeError, TypeError, KeyError):
            print("Data JSON bermasalah. Menggunakan data kosong.")
            return {"books": [], "members": [], "loans": []}

    def save_data(self, books, members, loans):
        data = {
            "books": [book.to_dict() for book in books],
            "members": [member.to_dict() for member in members],
            "loans": [loan.to_dict() for loan in loans]
        }

        with open(self.filename, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4, ensure_ascii=False)

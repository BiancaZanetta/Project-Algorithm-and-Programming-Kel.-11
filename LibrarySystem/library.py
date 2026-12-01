from models import Book, Member, Loan
from storage import Storage
from algorithms import linear_search, binary_search, merge_sort


class Library:
    def __init__(self):
        self.storage = Storage()
        data = self.storage.load_data()

        self.books = data["books"]
        self.members = data["members"]
        self.loans = data["loans"]

    def save(self):
        self.storage.save_data(
            self.books,
            self.members,
            self.loans
        )

    def add_book(self, book_id, title, author, category, year):
        if any(book.book_id == book_id for book in self.books):
            return False

        book = Book(book_id, title, author, category, year)
        self.books.append(book)
        self.save()
        return True

    def add_member(self, member_id, name):
        if any(member.member_id == member_id for member in self.members):
            return False

        member = Member(member_id, name)
        self.members.append(member)
        self.save()
        return True

    def borrow_book(self, book_id, member_id):
        book = next(
            (b for b in self.books if b.book_id == book_id), None
        )

        member = next(
            (m for m in self.members if m.member_id == member_id), None
        )

        if book is None:
            return "Buku tidak ditemukan."

        if member is None:
            return "Anggota tidak ditemukan."

        if book.status != "Tersedia":
            return "Buku sedang dipinjam."

        loan_id = f"L{len(self.loans) + 1:03d}"
        loan = Loan.create(loan_id, book_id, member_id)

        book.status = "Dipinjam"
        self.loans.append(loan)
        self.save()

        return f"Peminjaman berhasil. Jatuh tempo: {loan.due_date}"

    def return_book(self, book_id):
        loan = next(
            (
                l for l in self.loans
                if l.book_id == book_id and l.return_date is None
            ),
            None
        )

        if loan is None:
            return "Tidak ada peminjaman aktif untuk buku ini."

        from datetime import date

        loan.return_date = date.today().isoformat()

        book = next(
            (b for b in self.books if b.book_id == book_id), None
        )

        if book:
            book.status = "Tersedia"

        fine = loan.calculate_fine()
        self.save()

        return f"Buku berhasil dikembalikan. Denda: Rp{fine:,}"

    def delete_book(self, book_id):
        book = next(
            (b for b in self.books if b.book_id == book_id), None
        )

        if book is None:
            return "Buku tidak ditemukan."

        if book.status == "Dipinjam":
            return "Buku sedang dipinjam dan tidak dapat dihapus."

        self.books.remove(book)
        self.save()

        return "Buku berhasil dihapus."

    def search_linear(self, keyword):
        return linear_search(self.books, keyword)

    def search_binary(self, title):
        return binary_search(self.books, title)

    def sort_books(self, sort_by, ascending=True):
        return merge_sort(self.books, sort_by, ascending)

    def get_active_loans(self):
        return [
            loan for loan in self.loans
            if loan.return_date is None
        ]
from library import Library

library = Library()


def show_books(books):
    if not books:
        print("\nTidak ada data buku.")
        return

    print("\n" + "=" * 75)
    print(f"{'ID':<8} {'Judul':<25} {'Penulis':<18} {'Tahun':<8} {'Status'}")
    print("=" * 75)

    for book in books:
        print(
            f"{book.book_id:<8} "
            f"{book.title[:24]:<25} "
            f"{book.author[:17]:<18} "
            f"{book.year:<8} "
            f"{book.status}"
        )

    print("=" * 75)


def main():
    while True:
        print("\n================================")
        print("      LIBRARY MANAGEMENT")
        print("================================")
        print("1. Tambah Buku")
        print("2. Tambah Anggota")
        print("3. Lihat Semua Buku")
        print("4. Pinjam Buku")
        print("5. Kembalikan Buku")
        print("6. Hapus Buku")
        print("7. Linear Search")
        print("8. Binary Search")
        print("9. Merge Sort")
        print("10. Lihat Peminjaman Aktif")
        print("0. Keluar")
        print("================================")

        choice = input("Pilih menu: ")

        if choice == "1":
            book_id = input("ID Buku: ")
            title = input("Judul: ")
            author = input("Penulis: ")
            category = input("Kategori: ")

            try:
                year = int(input("Tahun terbit: "))
                if year < 0:
                    print("Tahun tidak valid.")
                    continue
            except ValueError:
                print("Tahun harus berupa angka.")
                continue

            if library.add_book(book_id, title, author, category, year):
                print("Buku berhasil ditambahkan.")
            else:
                print("ID buku sudah digunakan.")

        elif choice == "2":
            member_id = input("ID Anggota: ")
            name = input("Nama Anggota: ")

            if library.add_member(member_id, name):
                print("Anggota berhasil ditambahkan.")
            else:
                print("ID anggota sudah digunakan.")

        elif choice == "3":
            show_books(library.books)

        elif choice == "4":
            book_id = input("ID Buku: ")
            member_id = input("ID Anggota: ")
            print(library.borrow_book(book_id, member_id))

        elif choice == "5":
            book_id = input("ID Buku: ")
            print(library.return_book(book_id))

        elif choice == "6":
            book_id = input("ID Buku: ")
            print(library.delete_book(book_id))

        elif choice == "7":
            keyword = input("Masukkan keyword: ")
            results = library.search_linear(keyword)
            show_books(results)

        elif choice == "8":
            title = input("Masukkan judul buku secara tepat: ")
            result = library.search_binary(title)

            if result:
                show_books([result])
            else:
                print("Buku tidak ditemukan.")

        elif choice == "9":
            print("\nUrutkan berdasarkan:")
            print("1. Judul")
            print("2. Penulis")
            print("3. Tahun")
            print("4. Status")

            option = input("Pilih: ")

            fields = {
                "1": "title",
                "2": "author",
                "3": "year",
                "4": "status"
            }

            if option not in fields:
                print("Pilihan tidak valid.")
                continue

            order = input("1. Ascending | 2. Descending: ")

            if order not in ("1", "2"):
                print("Pilihan tidak valid.")
                continue

            books = library.sort_books(
                fields[option],
                ascending=(order == "1")
            )

            show_books(books)

        elif choice == "10":
            loans = library.get_active_loans()

            if not loans:
                print("Tidak ada peminjaman aktif.")
            else:
                for loan in loans:
                    print(
                        f"Loan ID: {loan.loan_id} | "
                        f"Buku: {loan.book_id} | "
                        f"Anggota: {loan.member_id} | "
                        f"Jatuh tempo: {loan.due_date}"
                    )

        elif choice == "0":
            library.save()
            print("Terima kasih telah menggunakan sistem perpustakaan!")
            break

        else:
            print("Pilihan tidak valid.")


if __name__ == "__main__":
    main()

def linear_search(books, keyword):
    results = []
    keyword = keyword.lower()

    for book in books:
        if (keyword in book.title.lower()
                or keyword in book.author.lower()
                or keyword in book.category.lower()):
            results.append(book)

    return results


def binary_search(books, title):
    sorted_books = sorted(books, key=lambda book: book.title.lower())

    low = 0
    high = len(sorted_books) - 1
    title = title.lower()

    while low <= high:
        mid = (low + high) // 2
        current_title = sorted_books[mid].title.lower()

        if current_title == title:
            return sorted_books[mid]

        elif current_title < title:
            low = mid + 1

        else:
            high = mid - 1

    return None


def merge_sort(books, sort_by="title", ascending=True):
    if len(books) <= 1:
        return books

    mid = len(books) // 2

    left = merge_sort(books[:mid], sort_by, ascending)
    right = merge_sort(books[mid:], sort_by, ascending)

    return merge(left, right, sort_by, ascending)


def merge(left, right, sort_by, ascending):
    result = []

    def get_value(book):
        if sort_by == "status":
            return book.status.lower()

        if sort_by == "year":
            return book.year

        if sort_by == "author":
            return book.author.lower()

        return book.title.lower()

    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if ascending:
            condition = get_value(left[i]) <= get_value(right[j])
        else:
            condition = get_value(left[i]) >= get_value(right[j])

        if condition:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result

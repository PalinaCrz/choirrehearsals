# === Stage 10: Постраничный вывод ===
# Project: ChoirRehearsals
def paginate_singers(singers, page=1, page_size=10):
    """Paginate a list of singers by page number and page size."""
    if page_size <= 0:
        page_size = 10
    if page < 1:
        page = 1
    start = (page - 1) * page_size
    end = start + page_size
    return singers[start:end], page, page_size


def total_pages(singers, page_size=10):
    """Return the total number of pages needed for the given singers list."""
    if page_size <= 0:
        page_size = 10
    return (len(singers) + page_size - 1) // page_size


def get_page_range(singers, page=1, page_size=10):
    """Return the index range [start, end) for the given page."""
    if page_size <= 0:
        page_size = 10
    if page < 1:
        page = 1
    total = len(singers)
    if page > total // page_size + (1 if total % page_size else 0):
        page = max(1, total // page_size + (1 if total % page_size else 0))
    start = (page - 1) * page_size
    end = min(start + page_size, total)
    return start, end, page

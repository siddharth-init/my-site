from tracemalloc import get_object_traceback

from django.shortcuts import get_object_or_404, render
from .models import Book
from django.http import Http404
from django.db.models import Avg

# Create your views here.


def index(request):
    all_books = Book.objects.all().order_by("-rating", "title")
    print(all_books)
    total_books = all_books.count()
    average_rating = all_books.aggregate(Avg("rating"))
    return render(
        request,
        "book_outlet/index.html",
        {
            "books": all_books,
            "total_books": total_books,
            "average_rating": average_rating["rating__avg"],
        },
    )


# def detail(request, book_id):
#     # try:
#     #     book = Book.objects.get(pk=book_id)
#     # except Book.DoesNotExist:
#     #     raise Http404("Book does not exist")
#     book = get_object_or_404(Book, pk=book_id)
#     book = Book.objects.get(pk=book_id)
#     return render(request, "book_outlet/detail.html", {"book": book})


def detail(request, slug):
    book = get_object_or_404(Book, slug=slug)
    return render(request, "book_outlet/detail.html", {"book": book})

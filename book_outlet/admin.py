from django.contrib import admin

# Register your models here.
from .models import Book, Author, Address, Country


class CountryAdmin(admin.ModelAdmin):
    list_display = ("name", "code")
    search_fields = ("name", "code")
    list_filter = ("name", "code")


admin.site.register(Country, CountryAdmin)


class BookAdmin(admin.ModelAdmin):
    list_display = ("title", "author", "rating", "is_best_seller")
    list_filter = ("rating", "is_best_seller", "author")
    search_fields = ("title", "author")
    prepopulated_fields = {"slug": ("title",)}


admin.site.register(Book, BookAdmin)


class AuthorAdmin(admin.ModelAdmin):
    list_display = ("first_name", "last_name", "address")
    search_fields = ("first_name", "last_name")
    list_filter = ("first_name", "last_name")


admin.site.register(Author, AuthorAdmin)


class AddressAdmin(admin.ModelAdmin):
    pass


admin.site.register(Address, AddressAdmin)

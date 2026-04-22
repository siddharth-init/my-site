from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from django.urls import reverse
from django.utils.text import slugify


# Create your models here .....

# Country Model
class Country(models.Model):
    name = models.CharField(max_length=255)
    code = models.CharField(max_length=2)

    def country_name(self):
        return f"{self.name} ({self.code})"

    def __str__(self):
        return self.country_name()


# one to one relationship
class Address(models.Model):
    street = models.CharField(max_length=255)
    city = models.CharField(max_length=255)
    state = models.CharField(max_length=255)
    zipcode = models.CharField(max_length=255)

    class Meta:
        verbose_name_plural = "Address Entries"

    def author_full_address(self):
        return f"{self.street} {self.city} {self.state} {self.zipcode}"

    def __str__(self):
        return self.author_full_address()


class Author(models.Model):
    first_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=255)
    address = models.OneToOneField(Address, on_delete=models.CASCADE, null=True)

    def author_name(self):
        return f"{self.first_name} {self.last_name}"

    def __str__(self):
        return self.author_name()


class Book(models.Model):
    title = models.CharField(max_length=255)
    # foreign key for ONE TO MANY Relationship : one author - multiple books
    author = models.ForeignKey(Author, on_delete=models.CASCADE, null=True)
    rating = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    is_best_seller = models.BooleanField(default=False)
    slug = models.SlugField(null=False, default="", db_index=True, unique=True)
    published_country = models.ManyToManyField(Country)

    def __str__(self):
        return f"{self.title} by {self.author}"

    # def __save__(self, *args, **kwargs):
    #     self.slug = slugify(self.title)
    #     super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse("detail", args={self.slug})  # type: ignore

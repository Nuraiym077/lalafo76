from django.db import models
from phonenumber_field.modelfields import PhoneNumberField


class Category(models.Model):
    category_name = models.CharField(max_length=35, unique=True)

    def __str__(self):
        return self.category_name

class Product(models.Model):
    product_category = models.ForeignKey(Category, on_delete=models.CASCADE)
    product_name = models.CharField(max_length=50)
    product_image = models.ImageField(upload_to='media/')
    product_price = models.PositiveSmallIntegerField()
    text = models.TextField()
    create_date = models.DateField(auto_now_add=True)
    phone_number = PhoneNumberField()

    def __str__(self):
        return self.product_name

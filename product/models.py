from django.core.exceptions import ValidationError
from django.db import transaction
from django.db import models
from django.conf import settings


# Create your models here.
class Category(models.Model):
    name=models.CharField(max_length=100,unique=True)
    slug=models.SlugField(max_length=100,unique=True)
    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Product(models.Model):
    title=models.CharField(max_length=200)
    description=models.TextField(blank=True,null=True)
    price=models.DecimalField(max_digits=10,decimal_places=2)
    quantity=models.PositiveIntegerField()
    image=models.ImageField(upload_to='product/')
    category=models.ForeignKey(Category,on_delete=models.CASCADE,related_name='products')
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Order(models.Model):
    STATUS_CHOICES = (
        ('new', 'New'),
        ('paid', 'Paid'),
        ('canceled', 'Canceled'),
    )
    user = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)
    product = models.ForeignKey(Product,on_delete=models.CASCADE)
    count = models.PositiveIntegerField()
    quantity = models.PositiveIntegerField()
    total_price = models.DecimalField(max_digits=10, decimal_places=2, editable=False)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='new')
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        self.total_price = self.product.price * self.count

        if self.quantity > self.product.quantity:
            raise ValidationError('Mashsulot yetarli emas')

        with transaction.atomic():
            self.product.quantity -= self.quantity
            self.product.save()
            super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.user.username} oldi {self.product.title} dan {self.count} dona"
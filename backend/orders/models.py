from django.db import models
from customers.models import Customer

class Order(models.Model):

    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('accepted', 'Accepted'),
        ('printing', 'Printing'),
        ('ready', 'Ready for Pickup'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]

    customer = models.ForeignKey(
        Customer,
        on_delete=models.CASCADE,
        related_name='orders'
    )

    order_date = models.DateTimeField(auto_now_add=True)

    total_amount = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        default=0
    )

    order_status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending'
    )

    def __str__(self):
        return f"Order {self.id} - {self.customer.name}"


# Create your models here.

class UploadedFile(models.Model):

    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        related_name='files'
    )

    file = models.FileField(upload_to='documents/')

    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.file.name

class PrintDetails(models.Model):

    COLOUR_CHOICES = [
        ('bw', 'Black & White'),
        ('colour', 'Colour'),
    ]

    SIDE_CHOICES = [
        ('single', 'Single Side'),
        ('double', 'Double Side'),
    ]

    uploaded_file = models.OneToOneField(
        UploadedFile,
        on_delete=models.CASCADE,
        related_name='print_details'
    )

    number_of_copies = models.PositiveIntegerField(default=1)

    colour_type = models.CharField(
        max_length=10,
        choices=COLOUR_CHOICES,
        default='bw'
    )

    print_side = models.CharField(
        max_length=10,
        choices=SIDE_CHOICES,
        default='single'
    )

    page_range = models.CharField(
        max_length=100,
        default='all'
    )

    def __str__(self):
        return f"{self.uploaded_file.file.name} - {self.number_of_copies} copies"

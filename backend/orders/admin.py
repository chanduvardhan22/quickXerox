
from django.contrib import admin
from .models import Order, UploadedFile, PrintDetails

admin.site.register(Order)
admin.site.register(UploadedFile)
admin.site.register(PrintDetails)
# Register your models here.

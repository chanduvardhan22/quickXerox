

from django.urls import path
from . import views

urlpatterns = [
    path('csrf/', views.get_csrf_token, name='csrf'),
    path('customers/', views.create_customer, name='create_customer'),
    path('upload/',views.upload_document,name="upload_document"),
    ]


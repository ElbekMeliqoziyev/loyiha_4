from django.urls import path
from .views import home, detail, create, edit, delete

urlpatterns = [
    path('',home),
    path('detail/<int:id>/', detail, name='detail'),
    path('create',create, name='create'),
    path('edit/<int:id>/', edit, name='edit'),
    path('delete/<int:id>/', delete, name='delete')
]
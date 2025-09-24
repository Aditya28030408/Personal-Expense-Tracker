from django.urls import path
from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("upload/", views.upload_csv, name="upload"),
    path("tx/<int:pk>/", views.edit_transaction, name="edit_txn"),
    path("categories/", views.manage_categories, name="categories"),
]

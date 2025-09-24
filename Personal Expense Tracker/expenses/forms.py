from django import forms
from .models import Transaction, Category

class UploadCSVForm(forms.Form):
    file = forms.FileField()

class TransactionForm(forms.ModelForm):
    class Meta:
        model = Transaction
        fields = ["date", "description", "amount", "is_income", "category"]

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ["name", "keywords"]

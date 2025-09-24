from django.db import models
from django.utils import timezone

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    keywords = models.TextField(blank=True, help_text="Comma-separated keywords for fallback rules")
    def __str__(self):
        return self.name

class BudgetRule(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    monthly_limit = models.DecimalField(max_digits=12, decimal_places=2)
    def __str__(self):
        return f"{self.category.name} – ₹{self.monthly_limit}"

class Transaction(models.Model):
    date = models.DateField(default=timezone.now)
    description = models.CharField(max_length=255)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    is_income = models.BooleanField(default=False)
    category = models.ForeignKey(Category, null=True, blank=True, on_delete=models.SET_NULL, related_name='transactions')
    predicted_category = models.ForeignKey(Category, null=True, blank=True, on_delete=models.SET_NULL, related_name='predicted_transactions')
    def __str__(self):
        sign = "+" if self.is_income else "-"
        return f"{self.date} {sign}₹{self.amount} {self.description[:20]}"

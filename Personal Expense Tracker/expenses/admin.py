from django.contrib import admin
from .models import Category, BudgetRule, Transaction

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name",)

@admin.register(BudgetRule)
class BudgetRuleAdmin(admin.ModelAdmin):
    list_display = ("category", "monthly_limit")

@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ("date", "description", "amount", "is_income", "category", "predicted_category")
    list_filter = ("is_income", "category")
    search_fields = ("description",)

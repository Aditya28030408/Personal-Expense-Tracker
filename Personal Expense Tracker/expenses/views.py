from __future__ import annotations
from datetime import date
from calendar import monthrange
from django.contrib import messages
from django.db.models import Sum
from django.shortcuts import render, redirect
from django.urls import reverse

from .forms import UploadCSVForm, TransactionForm, CategoryForm
from .models import Transaction, Category, BudgetRule
from .services import import_csv

def dashboard(request):
    today = date.today()
    month_start = date(today.year, today.month, 1)
    month_end = date(today.year, today.month, monthrange(today.year, today.month)[1])

    txns = Transaction.objects.filter(date__range=(month_start, month_end)).order_by("-date")
    spent = txns.filter(is_income=False).aggregate(Sum("amount"))["amount__sum"] or 0
    income = txns.filter(is_income=True).aggregate(Sum("amount"))["amount__sum"] or 0

    budgets = []
    for br in BudgetRule.objects.select_related("category"):
        cat_spent = txns.filter(is_income=False, category=br.category).aggregate(Sum("amount"))["amount__sum"] or 0
        budgets.append({"category": br.category.name, "limit": br.monthly_limit, "spent": cat_spent, "over": cat_spent > br.monthly_limit})

    return render(request, "expenses/dashboard.html", {"txns": txns, "spent": spent, "income": income, "budgets": budgets})

def upload_csv(request):
    if request.method == "POST":
        form = UploadCSVForm(request.POST, request.FILES)
        if form.is_valid():
            count = import_csv(request.FILES["file"])
            messages.success(request, f"Imported {count} transactions")
            return redirect(reverse("dashboard"))
    else:
        form = UploadCSVForm()
    return render(request, "expenses/upload.html", {"form": form})

def edit_transaction(request, pk):
    t = Transaction.objects.get(pk=pk)
    if request.method == "POST":
        form = TransactionForm(request.POST, instance=t)
        if form.is_valid():
            form.save()
            messages.success(request, "Transaction updated")
            return redirect(reverse("dashboard"))
    else:
        form = TransactionForm(instance=t)
    return render(request, "expenses/edit_transaction.html", {"form": form, "txn": t})

def manage_categories(request):
    if request.method == "POST":
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Category saved")
            return redirect(reverse("categories"))
    else:
        form = CategoryForm()
    cats = Category.objects.all().order_by("name")
    return render(request, "expenses/categories.html", {"form": form, "cats": cats})

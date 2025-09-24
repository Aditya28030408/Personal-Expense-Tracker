from __future__ import annotations
import csv
from io import StringIO
from decimal import Decimal
from datetime import datetime
from django.db import transaction as db_txn
from django.utils import timezone
from .models import Transaction
from .ml import predict_category

def import_csv(file) -> int:
    if isinstance(file, (bytes, bytearray)):
        text = file.decode("utf-8", errors="ignore")
    elif hasattr(file, "read"):
        text = file.read().decode("utf-8", errors="ignore")
    else:
        raise ValueError("Unsupported file type")

    reader = csv.DictReader(StringIO(text))
    count = 0
    with db_txn.atomic():
        for row in reader:
            try:
                dt = datetime.fromisoformat(row.get("Date", "")).date()
            except Exception:
                dt = timezone.now().date()
            desc = (row.get("Description") or "").strip()
            amt = Decimal(str(row.get("Amount", 0)).replace(",", ""))
            type_str = (row.get("Type") or "").upper()
            is_income = type_str in {"CREDIT", "CR"} or amt > 0
            if amt < 0:
                amt = -amt

            t = Transaction.objects.create(
                date=dt,
                description=desc,
                amount=amt,
                is_income=is_income,
            )
            cat = predict_category(desc)
            if cat:
                t.predicted_category = cat
                t.save(update_fields=["predicted_category"])
            count += 1
    return count

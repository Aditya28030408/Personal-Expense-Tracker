from django.core.management.base import BaseCommand
from expenses.ml import train_from_transactions

class Command(BaseCommand):
    help = "Train categorization model from existing labeled transactions"
    def handle(self, *args, **options):
        n, k = train_from_transactions()
        if n == 0:
            self.stdout.write(self.style.WARNING("No training data found. Add labeled transactions first."))
        else:
            self.stdout.write(self.style.SUCCESS(f"Trained on {n} rows across {k} categories."))

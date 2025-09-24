from django.test import TestCase
from .models import Category
from .ml import predict_category, train_from_transactions

class MLTests(TestCase):
    def test_train_no_data(self):
        n, k = train_from_transactions()
        self.assertEqual((n, k), (0, 0))

    def test_keyword_fallback(self):
        c = Category.objects.create(name="Coffee", keywords="starbucks,cafe,brew")
        self.assertEqual(predict_category("STARBUCKS FC ROAD").id, c.id)

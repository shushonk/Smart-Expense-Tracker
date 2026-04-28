from django.db import models
from django.utils import timezone

class Expense(models.Model):
    CATEGORY_CHOICES = [
        ('Food', 'Food'),
        ('Travel', 'Travel'),
        ('Shopping', 'Shopping'),
        ('Education', 'Education'),
        ('Health', 'Health'),
        ('Bills', 'Bills'),
        ('Entertainment', 'Entertainment'),
        ('Others', 'Others'),
    ]

    title = models.CharField(max_length=100)
    amount = models.FloatField()
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    date = models.DateField()
    description = models.TextField(blank=True)
    tag = models.CharField(max_length=50, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.title} - ${self.amount}"

    class Meta:
        ordering = ['-date', '-created_at']

class Budget(models.Model):
    month = models.CharField(max_length=20, unique=True)
    monthly_limit = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.month} - ${self.monthly_limit}"

    @property
    def total_expenses(self):
        from datetime import datetime
        try:
            date_obj = datetime.strptime(self.month, '%Y-%m')
        except ValueError:
            return 0
        
        expenses = Expense.objects.filter(
            date__year=date_obj.year,
            date__month=date_obj.month
        )
        return sum(expense.amount for expense in expenses)

    @property
    def remaining_budget(self):
        return self.monthly_limit - self.total_expenses

    @property
    def is_exceeded(self):
        return self.total_expenses > self.monthly_limit

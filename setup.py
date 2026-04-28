#!/usr/bin/env python3
"""
Smart Expense Tracker - Quick Setup Script
Run this script to set up the application with sample data
"""

import os
import sys
import django
from django.core.management import execute_from_command_line

def setup_app():
    """Setup the Smart Expense Tracker application"""
    
    print("🚀 Setting up Smart Expense Tracker...")
    
    # Set up Django
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'smart_expense_tracker.settings')
    django.setup()
    
    # Run migrations
    print("📦 Running database migrations...")
    execute_from_command_line(['manage.py', 'migrate'])
    
    # Create sample data
    print("📊 Creating sample data...")
    from tracker.models import Expense, Budget
    from datetime import date, timedelta
    import random
    
    # Clear existing data
    Expense.objects.all().delete()
    Budget.objects.all().delete()
    
    # Create sample expenses
    categories = ['Food', 'Travel', 'Shopping', 'Education', 'Health', 'Bills', 'Entertainment', 'Others']
    titles = [
        'Grocery Shopping', 'Gas Station', 'Movie Tickets', 'Restaurant Dinner',
        'Online Course', 'Doctor Visit', 'Electric Bill', 'Coffee Shop',
        'Uber Ride', 'Amazon Purchase', 'Gym Membership', 'Book Purchase'
    ]
    
    for i in range(20):
        expense_date = date.today() - timedelta(days=random.randint(0, 60))
        Expense.objects.create(
            title=random.choice(titles),
            amount=round(random.uniform(5.0, 200.0), 2),
            category=random.choice(categories),
            date=expense_date,
            description=f'Sample expense {i+1}',
            tag=random.choice(['#college', '#food', '#travel', '#emergency', ''])
        )
    
    # Create budgets for current and previous months
    for months_back in range(3):
        budget_date = date.today().replace(day=1) - timedelta(days=months_back * 30)
        budget_month = budget_date.strftime('%Y-%m')
        Budget.objects.get_or_create(
            month=budget_month,
            defaults={'monthly_limit': 1000.0 + random.randint(-200, 500)}
        )
    
    print(f"✅ Created {Expense.objects.count()} sample expenses")
    print(f"✅ Created {Budget.objects.count()} monthly budgets")
    print("🎉 Setup complete!")
    
    # Display statistics
    from django.db.models import Sum
    total_expenses = Expense.objects.aggregate(total=Sum('amount'))['total'] or 0
    print(f"💰 Total sample expenses: ${total_expenses:.2f}")
    print(f"📅 Date range: {Expense.objects.order_by('date').first().date} to {Expense.objects.order_by('-date').first().date}")

if __name__ == '__main__':
    setup_app()

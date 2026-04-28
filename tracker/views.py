from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Sum, Count, Avg
from django.http import HttpResponse, JsonResponse
from django.contrib import messages
from django.utils import timezone
from datetime import datetime, timedelta
import csv
import json
from .models import Expense, Budget
from .forms import ExpenseForm, BudgetForm

def dashboard(request):
    # Get current month
    current_month = timezone.now().strftime('%Y-%m')
    
    # Get or create current budget
    current_budget = None
    try:
        current_budget = Budget.objects.get(month=current_month)
    except Budget.DoesNotExist:
        pass
    
    # Calculate totals
    all_expenses = Expense.objects.all()
    total_expenses = all_expenses.aggregate(Sum('amount'))['amount__sum'] or 0
    
    # Current month expenses
    current_month_expenses = all_expenses.filter(date__year=timezone.now().year, 
                                                date__month=timezone.now().month)
    monthly_total = current_month_expenses.aggregate(Sum('amount'))['amount__sum'] or 0
    
    # Weekly expenses (last 7 days)
    week_ago = timezone.now().date() - timedelta(days=7)
    weekly_expenses = all_expenses.filter(date__gte=week_ago)
    weekly_total = weekly_expenses.aggregate(Sum('amount'))['amount__sum'] or 0
    
    # Category-wise spending for current month
    category_data = current_month_expenses.values('category').annotate(
        total=Sum('amount'),
        count=Count('id')
    ).order_by('-total')
    
    # Highest spending category
    highest_category = category_data.first() if category_data else None
    
    # Recent expenses
    recent_expenses = all_expenses[:5]
    
    # Generate insights
    insights = generate_insights(current_budget, monthly_total, weekly_total, highest_category)
    
    # Prepare chart data
    pie_chart_data = prepare_pie_chart_data(category_data)
    
    context = {
        'total_expenses': total_expenses,
        'monthly_total': monthly_total,
        'weekly_total': weekly_total,
        'current_budget': current_budget,
        'remaining_budget': current_budget.remaining_budget if current_budget else 0,
        'budget_status': get_budget_status(current_budget, monthly_total),
        'highest_category': highest_category,
        'recent_expenses': recent_expenses,
        'insights': insights,
        'pie_chart_data': json.dumps(pie_chart_data),
        'expense_count': all_expenses.count(),
    }
    
    return render(request, 'dashboard.html', context)

def expense_list(request):
    expenses = Expense.objects.all()
    
    # Search functionality
    search_query = request.GET.get('search', '')
    if search_query:
        expenses = expenses.filter(
            title__icontains=search_query
        ) | expenses.filter(
            description__icontains=search_query
        ) | expenses.filter(
            tag__icontains=search_query
        )
    
    # Category filter
    category_filter = request.GET.get('category')
    if category_filter:
        expenses = expenses.filter(category=category_filter)
    
    # Month filter
    month_filter = request.GET.get('month')
    if month_filter:
        try:
            year, month = map(int, month_filter.split('-'))
            expenses = expenses.filter(date__year=year, date__month=month)
        except ValueError:
            pass
    
    # Calculate totals
    total_amount = expenses.aggregate(Sum('amount'))['amount__sum'] or 0
    
    context = {
        'expenses': expenses,
        'total_amount': total_amount,
        'search_query': search_query,
        'category_filter': category_filter,
        'month_filter': month_filter,
        'categories': Expense.CATEGORY_CHOICES,
    }
    
    return render(request, 'expense_list.html', context)

def add_expense(request):
    if request.method == 'POST':
        form = ExpenseForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Expense added successfully!')
            return redirect('expense_list')
    else:
        form = ExpenseForm()
    
    return render(request, 'add_expense.html', {'form': form})

def edit_expense(request, pk):
    expense = get_object_or_404(Expense, pk=pk)
    
    if request.method == 'POST':
        form = ExpenseForm(request.POST, instance=expense)
        if form.is_valid():
            form.save()
            messages.success(request, 'Expense updated successfully!')
            return redirect('expense_list')
    else:
        form = ExpenseForm(instance=expense)
    
    return render(request, 'edit_expense.html', {'form': form, 'expense': expense})

def delete_expense(request, pk):
    expense = get_object_or_404(Expense, pk=pk)
    
    if request.method == 'POST':
        expense.delete()
        messages.success(request, 'Expense deleted successfully!')
        return redirect('expense_list')
    
    return render(request, 'delete_expense.html', {'expense': expense})

def set_budget(request):
    current_month = timezone.now().strftime('%Y-%m')
    
    # Try to get existing budget
    budget = None
    try:
        budget = Budget.objects.get(month=current_month)
    except Budget.DoesNotExist:
        budget = None
    
    if request.method == 'POST':
        form = BudgetForm(request.POST, instance=budget)
        if form.is_valid():
            form.save()
            messages.success(request, 'Budget set successfully!')
            return redirect('dashboard')
    else:
        if budget:
            form = BudgetForm(instance=budget)
        else:
            form = BudgetForm(initial={'month': current_month})
    
    # Calculate percentage for template
    percentage = 0
    if budget and budget.monthly_limit > 0:
        percentage = (budget.total_expenses / budget.monthly_limit) * 100
    
    return render(request, 'budget.html', {'form': form, 'budget': budget, 'percentage': percentage})

def monthly_summary(request):
    # Get all months with expenses
    months = Expense.objects.dates('date', 'month', order='DESC')
    
    month_data = []
    for month in months:
        month_str = month.strftime('%Y-%m')
        expenses = Expense.objects.filter(date__year=month.year, date__month=month.month)
        
        total = expenses.aggregate(Sum('amount'))['amount__sum'] or 0
        count = expenses.count()
        
        # Get budget for this month
        budget = None
        try:
            budget = Budget.objects.get(month=month_str)
        except Budget.DoesNotExist:
            pass
        
        month_data.append({
            'month': month_str,
            'month_display': month.strftime('%B %Y'),
            'total': total,
            'count': count,
            'budget': budget,
            'remaining': (budget.monthly_limit - total) if budget else None,
            'exceeded': (total > budget.monthly_limit) if budget else False,
        })
    
    # Calculate summary statistics
    total_spent = sum(month['total'] for month in month_data)
    average_monthly = total_spent / len(month_data) if month_data else 0
    
    # Calculate budget hit rate
    exceeded_count = sum(1 for month in month_data if month['exceeded'])
    budget_count = sum(1 for month in month_data if month['budget'])
    success_rate = ((budget_count - exceeded_count) / budget_count * 100) if budget_count > 0 else 0
    
    return render(request, 'monthly_summary.html', {
        'month_data': month_data,
        'total_spent': total_spent,
        'average_monthly': average_monthly,
        'success_rate': success_rate
    })

def export_csv(request):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="expenses.csv"'
    
    writer = csv.writer(response)
    writer.writerow(['Title', 'Amount', 'Category', 'Date', 'Description', 'Tag', 'Created At'])
    
    expenses = Expense.objects.all().order_by('-date')
    for expense in expenses:
        writer.writerow([
            expense.title,
            expense.amount,
            expense.category,
            expense.date,
            expense.description,
            expense.tag,
            expense.created_at.strftime('%Y-%m-%d %H:%M:%S')
        ])
    
    return response

# Helper functions
def generate_insights(budget, monthly_total, weekly_total, highest_category):
    insights = []
    
    if budget:
        if monthly_total > budget.monthly_limit:
            insights.append({
                'type': 'warning',
                'message': f'⚠️ You have exceeded your monthly budget by ${monthly_total - budget.monthly_limit:.2f}!'
            })
        elif monthly_total > budget.monthly_limit * 0.8:
            insights.append({
                'type': 'info',
                'message': f'📊 You have used {((monthly_total/budget.monthly_limit)*100):.1f}% of your monthly budget.'
            })
        else:
            insights.append({
                'type': 'success',
                'message': f'✅ Great! You are within your budget with ${budget.remaining_budget:.2f} remaining.'
            })
    
    if highest_category:
        insights.append({
            'type': 'info',
            'message': f'📈 You spent the most on {highest_category["category"]} this month (${highest_category["total"]:.2f}).'
        })
    
    if weekly_total > monthly_total * 0.3:  # If weekly spending is more than 30% of monthly
        insights.append({
            'type': 'warning',
            'message': f'📅 Your weekly spending is high. Consider reducing expenses this week.'
        })
    
    if not insights:
        insights.append({
            'type': 'success',
            'message': '👍 Keep up the good work with your expense tracking!'
        })
    
    return insights

def get_budget_status(budget, monthly_total):
    if not budget:
        return 'no_budget'
    
    if monthly_total > budget.monthly_limit:
        return 'exceeded'
    elif monthly_total > budget.monthly_limit * 0.8:
        return 'warning'
    else:
        return 'good'

def prepare_pie_chart_data(category_data):
    labels = []
    data = []
    colors = ['#FF6384', '#36A2EB', '#FFCE56', '#4BC0C0', '#9966FF', '#FF9F40', '#FF6384', '#C9CBCF']
    
    for i, category in enumerate(category_data):
        labels.append(category['category'])
        data.append(float(category['total']))
    
    return {
        'labels': labels,
        'datasets': [{
            'data': data,
            'backgroundColor': colors[:len(labels)],
            'borderWidth': 2,
            'borderColor': '#fff'
        }]
    }

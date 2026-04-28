from django.contrib import admin
from .models import Expense, Budget

@admin.register(Expense)
class ExpenseAdmin(admin.ModelAdmin):
    list_display = ['title', 'amount', 'category', 'date', 'tag', 'created_at']
    list_filter = ['category', 'date', 'created_at']
    search_fields = ['title', 'description', 'tag']
    ordering = ['-date', '-created_at']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Expense Information', {
            'fields': ('title', 'amount', 'category', 'date')
        }),
        ('Additional Details', {
            'fields': ('description', 'tag')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

@admin.register(Budget)
class BudgetAdmin(admin.ModelAdmin):
    list_display = ['month', 'monthly_limit', 'total_expenses', 'remaining_budget', 'is_exceeded', 'created_at']
    list_filter = ['month', 'created_at']
    search_fields = ['month']
    ordering = ['-month']
    readonly_fields = ['created_at', 'updated_at']
    
    def total_expenses(self, obj):
        return f"${obj.total_expenses:.2f}"
    total_expenses.short_description = 'Total Spent'
    
    def remaining_budget(self, obj):
        remaining = obj.remaining_budget
        color = 'red' if remaining < 0 else 'green'
        return f'<span style="color: {color}">${remaining:.2f}</span>'
    remaining_budget.short_description = 'Remaining'
    remaining_budget.allow_tags = True
    
    def is_exceeded(self, obj):
        if obj.is_exceeded:
            return '<span style="color: red;">⚠️ Exceeded</span>'
        return '<span style="color: green;">✅ Within Budget</span>'
    is_exceeded.short_description = 'Budget Status'
    is_exceeded.allow_tags = True

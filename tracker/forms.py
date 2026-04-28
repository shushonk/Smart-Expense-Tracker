from django import forms
from .models import Expense, Budget
from datetime import datetime

class ExpenseForm(forms.ModelForm):
    class Meta:
        model = Expense
        fields = ['title', 'amount', 'category', 'date', 'description', 'tag']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control', 
                'placeholder': 'Enter expense title'
            }),
            'amount': forms.NumberInput(attrs={
                'class': 'form-control', 
                'placeholder': 'Enter amount',
                'step': '0.01',
                'min': '0'
            }),
            'category': forms.Select(attrs={'class': 'form-control'}),
            'date': forms.DateInput(attrs={
                'class': 'form-control', 
                'type': 'date'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control', 
                'rows': 3,
                'placeholder': 'Add description (optional)'
            }),
            'tag': forms.TextInput(attrs={
                'class': 'form-control', 
                'placeholder': 'Add tag (e.g., #college, #food)'
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if not self.instance.pk:  # If creating new expense
            self.fields['date'].initial = datetime.now().date()

class BudgetForm(forms.ModelForm):
    class Meta:
        model = Budget
        fields = ['month', 'monthly_limit']
        widgets = {
            'month': forms.TextInput(attrs={
                'class': 'form-control', 
                'placeholder': 'YYYY-MM (e.g., 2024-01)'
            }),
            'monthly_limit': forms.NumberInput(attrs={
                'class': 'form-control', 
                'placeholder': 'Enter monthly budget',
                'step': '0.01',
                'min': '0'
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if not self.instance.pk:  # If creating new budget
            current_month = datetime.now().strftime('%Y-%m')
            self.fields['month'].initial = current_month

    def clean_month(self):
        month = self.cleaned_data.get('month')
        try:
            datetime.strptime(month, '%Y-%m')
        except ValueError:
            raise forms.ValidationError('Please enter a valid month in YYYY-MM format')
        return month

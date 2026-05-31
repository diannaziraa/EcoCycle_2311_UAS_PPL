from django import forms
from .models import WasteCategory


class WasteCategoryForm(forms.ModelForm):
    class Meta:
        model = WasteCategory
        fields = ['name', 'slug', 'description', 'is_active']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'slug': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }


from .models import WasteTransaction


class WasteTransactionForm(forms.ModelForm):
    class Meta:
        model = WasteTransaction
        fields = ['category', 'title', 'description', 'weight_kg', 'photo', 'pickup_address']
        widgets = {
            'category': forms.Select(attrs={'class': 'form-select'}),
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'weight_kg': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'photo': forms.ClearableFileInput(attrs={'class': 'form-control'}),
            'pickup_address': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }


class TransactionStatusForm(forms.ModelForm):
    class Meta:
        model = WasteTransaction
        fields = ['status']
        widgets = {
            'status': forms.Select(attrs={'class': 'form-select'}),
        }

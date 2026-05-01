from django import forms
from .models import Shelves

class ShelfStatusForm(forms.ModelForm):
    class Meta:
        model = Shelves
        fields = ['status']
        widgets = {
            'status': forms.Select(attrs={
                'class': 'bg-gray-50 border border-gray-300 text-gray-900 text-sm rounded-lg focus:ring-blue-500 focus:border-blue-500 block w-full p-2.5'
            })
        }
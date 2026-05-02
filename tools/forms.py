from django import forms
from .models import SpecialTool

class SpecialToolForm(forms.ModelForm):
    class Meta:
        model = SpecialTool
        fields = ['name', 'part_number', 'serial_number', 'last_calibrated', 'next_due_date', 'certificate']
        widgets = {
            'last_calibrated': forms.DateInput(attrs={'type': 'date'}),
            'next_due_date': forms.DateInput(attrs={'type': 'date'}),
        }

class XLSImportForm(forms.Form):
    xls_file = forms.FileField(label="Upload Tool Data (.xlsx)")

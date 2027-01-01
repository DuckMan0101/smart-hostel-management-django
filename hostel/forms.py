from django import forms
from .models import Resident

class ResidentAdmissionForm(forms.ModelForm):
    class Meta:
        model = Resident
        fields = [
            'name', 'dob', 'residential_address',
            'father_name', 'father_mobile',
            'mother_name', 'mother_mobile',
            'phone', 'email', 'identity_proof', 'nationality',
            'room', 'rent_due', 'amount_paid',
            'agreed_to_terms',
        ]
        widgets = {
            'dob': forms.DateInput(attrs={'type': 'date'}),
            'residential_address': forms.Textarea(attrs={'rows': 2}),
            'agreed_to_terms': forms.CheckboxInput(attrs={'required': True}),
        }
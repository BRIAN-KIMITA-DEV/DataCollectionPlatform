from django import forms
from .models import Household

class HouseholdRegistrationForm(forms.ModelForm):
    class Meta:
        model = Household
        fields = ['household_number', 'household_head_name', 'ward', 'village', 'physical_address', 'phone_number',]
    def clean_household_number(self):
#If someone enters " MUK-RUG-001 ", Django removes the extra spaces before saving
        household_number = self.cleaned_data['household_number']
        return household_number.strip()
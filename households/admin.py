from django.contrib import admin
from .models import Household


@admin.register(Household)
class HouseholdAdmin(admin.ModelAdmin):
    list_display = ('household_number', 'household_head_name', 'ward', 'village', 'registration_source','is_active',)

    list_filter = ( 'ward', 'registration_source', 'is_active',)

    search_fields = ( 'household_number', 'household_head_name', 'village',)
#Prevents manual editing of automatic timestamps.
    readonly_fields = ('created_at', 'updated_at',)

from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User
# Register your models here.
@admin.register(User)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ('Survey Role', {'fields': ('role',)}),  )

    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Survey Role', {'fields': ('role',)}),  )

    list_display =  ('username', 'email', 'first_name', 'last_name', 'role', 'is_active')
    list_filter = ('role', 'is_active', 'is_staff')
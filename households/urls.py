from django.urls import path
from . import views

app_name = 'households'

urlpatterns = [
    path('register/', views.register_household, name='register'),
    path('list/', views.household_list, name='list'),
    path('<int:pk>/', views.household_detail, name='detail'),
    path('<int:pk>/toggle-status/', views.toggle_household_status, name='toggle_status'),
]
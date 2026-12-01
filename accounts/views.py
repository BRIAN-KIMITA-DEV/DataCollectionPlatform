from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import User    
# Create your views here.
#its a decorator that ensures only authenticated users can access the dashboard view. If a user is not logged in, they will be redirected to the login page.
@login_required
def dashboard(request):
    #dashboard_titles: maps each user role to a specific dashboard title. This allows the application to display a role-specific title on the dashboard page.
    dashboard_titles = {
        User.Roles.ADMIN: 'Administrator Dashboard',
        User.Roles.MANAGER: 'Survey Manager Dashboard',
        User.Roles.SUPERVISOR: 'Field Supervisor Dashboard',
        User.Roles.ENUMERATOR: 'Enumerator Dashboard',
    }
#request.user.role identifies the role of the currently logged-in user.    
    dashboard_title = dashboard_titles.get(request.user.role, 'Dashboard')
    return render(request, 'accounts/dashboard_placeholder.html', {'dashboard_title': dashboard_title})
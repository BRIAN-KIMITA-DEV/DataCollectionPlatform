from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import User    
# Create your views here.
#its a decorator that ensures only authenticated users can access the dashboard view. If a user is not logged in, they will be redirected to the login page.

@login_required
def dashboard(request):

    dashboard_titles = {
        User.Roles.ADMIN: 'Administrator Dashboard',
        User.Roles.MANAGER: 'Survey Manager Dashboard',
        User.Roles.SUPERVISOR: 'Field Supervisor Dashboard',
        User.Roles.ENUMERATOR: 'Enumerator Dashboard',
    }

    dashboard_title = dashboard_titles.get(
        request.user.role, 'Dashboard'
    )

    context = {
        'dashboard_title': dashboard_title,
    }

# Administrator dashboard statistics
    if request.user.role == User.Roles.ADMIN:
#Adds the statistics to the template context.
        context.update({
#Counts all registered users.
            'total_users': User.objects.count(),
#Counts all users with the role of SURVEY MANAGER.
            'total_managers': User.objects.filter(
                role=User.Roles.MANAGER
            ).count(),
            'total_enumerators': User.objects.filter(
                role=User.Roles.ENUMERATOR
            ).count(),
            'total_supervisors': User.objects.filter(
                role=User.Roles.SUPERVISOR  
            ).count(),
        })
    
    # Survey Manager dashboard statistics
    elif request.user.role == User.Roles.MANAGER:
        context.update({
            'total_supervisors': User.objects.filter(
                role=User.Roles.SUPERVISOR
            ).count(),

            'total_enumerators': User.objects.filter(
                role=User.Roles.ENUMERATOR
            ).count(),
        })
    
    # Field Supervisor dashboard statistics
    elif request.user.role == User.Roles.SUPERVISOR:
        context.update({
            'total_enumerators': User.objects.filter(
                role=User.Roles.ENUMERATOR
            ).count(),
        })
    
# Enumerator dashboard statistics
    elif request.user.role == User.Roles.ENUMERATOR:
        context.update({
            'assigned_households': 0,
            'completed_interviews': 0,
            'pending_interviews': 0,
        })


    return render(request, 'accounts/dashboard_placeholder.html', context)


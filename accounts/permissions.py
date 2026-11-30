#BasePermission: Django REST Framework's base class for custom API permissions.
from rest_framework.permissions import BasePermission
#HasRole: provides reusable permission logic.
class HasRole(BasePermission):

#allowed_roles: defines which roles can access a particular API.
    allowed_roles=()

    def has_permission(self, request, view):
        user = request.user
#is_authenticated: ensures the user is logged in.
        if user.is_authenticated:
            return user.role in self.allowed_roles
        return False
class  IsAdministrator(HasRole):
    allowed_roles = ('ADMIN',)

class IsSurveyManager(HasRole):
    allowed_roles = ('MANAGER',)

class IsFieldSupervisor(HasRole):
    allowed_roles = ('SUPERVISOR',)

class IsEnumerator(HasRole):
    allowed_roles = ('ENUMERATOR',)
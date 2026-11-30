

from django.test import SimpleTestCase
from types import SimpleNamespace

from .permissions import (IsAdministrator,IsSurveyManager,IsFieldSupervisor,IsEnumerator,)

# Create your tests here.
class RolePermissionTests(SimpleTestCase):
#setUp: initializes the test environment and creates instances of each permission class for testing.
    def setUp(self):
        self.permissions = {
            'ADMIN': IsAdministrator(),
            'MANAGER': IsSurveyManager(),
            'SUPERVISOR': IsFieldSupervisor(),
            'ENUMERATOR': IsEnumerator(),
        }
#test_administrator_permission: verifies that a user with the 'ADMIN' role has access to the IsAdministrator permission.
    def test_administrator_permission(self):
        self.assertTrue(
            self.check_permission('ADMIN', 'ADMIN')
        )
#test_manager_permission: verifies that a user with the 'MANAGER' role has access to the IsSurveyManager permission.
    def test_manager_permission(self):
        self.assertTrue(
            self.check_permission('MANAGER', 'MANAGER')
        )
#test_supervisor_permission: verifies that a user with the 'SUPERVISOR' role has access to the IsFieldSupervisor permission.
    def test_supervisor_permission(self):
        self.assertTrue(
            self.check_permission('SUPERVISOR', 'SUPERVISOR')
        )
#test_enumerator_permission: verifies that a user with the 'ENUMERATOR' role has access to the IsEnumerator permission.
    def test_enumerator_permission(self):
        self.assertTrue(
            self.check_permission('ENUMERATOR', 'ENUMERATOR')
        )
#test_wrong_role_is_denied: ensures that a user with a role that does not match the required permission is denied access.
    def test_wrong_role_is_denied(self):
        self.assertFalse(
            self.check_permission('ENUMERATOR', 'MANAGER')
        )
#unauthenticated users should be denied access to all roles.
    def test_unauthenticated_user_is_denied(self):
        self.assertFalse(
            self.check_permission(
                'ADMIN',
                'ADMIN',
                authenticated=False
            )
        )

    def check_permission(self, permission_role, user_role,
                         authenticated=True):

        request = SimpleNamespace(
            user=SimpleNamespace(
                is_authenticated=authenticated,
                role=user_role
            )
        )

        return self.permissions[permission_role].has_permission(
            request, None
        )
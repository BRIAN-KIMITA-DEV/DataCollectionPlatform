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
#check_permission: helper method to simulate a request with a specific user role and authentication status, and check if the permission is granted.
#permission_role: identifies the permission class being tested.
#user_role: identifies the role assigned to the simulated user.
#authenticated=True: assumes the user is logged in unless we specify otherwise.
    def check_permission(self, permission_role, user_role, authenticated=True):
#SimpleNamespace helps us create a simple object that behaves like the part of a request we need.
        request = SimpleNamespace(user=SimpleNamespace(is_authenticated=authenticated, role=user_role ))

        return self.permissions[permission_role].has_permission(
            request, None
        )
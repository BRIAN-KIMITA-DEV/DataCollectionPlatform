
from django.test import TestCase
from django.contrib.auth import get_user_model
from django.db import IntegrityError, transaction
from households.models import Household
from locations.models import County, SubCounty, Ward
from households.forms import HouseholdRegistrationForm
User = get_user_model()


class HouseholdModelTest(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='testpassword',
            role=User.Roles.ADMIN
        )

        self.county = County.objects.create(
            name='Nyeri',
            code='19'
        )

        self.sub_county = SubCounty.objects.create(
            county=self.county,
            name='Mukurwe-ini',
            code='1907'
        )

        self.ward = Ward.objects.create(
            sub_county=self.sub_county,
            name='Rugi',
            code='MUK-W01'
        )

    def test_household_creation(self):
        household = Household.objects.create(
            household_number='MUK-RUG-001',
            household_head_name='John Kamau',
            ward=self.ward,
            village='Rugi Village',
            created_by=self.user,
        )

        self.assertEqual(household.household_number, 'MUK-RUG-001')
        self.assertEqual(household.ward, self.ward)
        self.assertEqual(
            household.registration_source,
            Household.RegistrationSource.MANUAL
        )

    def test_ward_can_access_households(self):
        household = Household.objects.create(
            household_number='MUK-RUG-002',
            household_head_name='Mary Wanjiku',
            ward=self.ward,
            village='Rugi Village',
            created_by=self.user,
        )

        self.assertIn(household, self.ward.households.all())

    def test_duplicate_household_number_is_rejected(self):
        Household.objects.create(
            household_number='MUK-RUG-003',
            household_head_name='Peter Kamau',
            ward=self.ward,
            village='Rugi Village',
            created_by=self.user,
        )

        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Household.objects.create(
                    household_number='MUK-RUG-003',
                    household_head_name='Jane Wanjiku',
                    ward=self.ward,
                    village='Rugi Village',
                    created_by=self.user,
                )

    def test_upload_registration_source(self):
        household = Household.objects.create(
            household_number='MUK-RUG-004',
            household_head_name='James Mwangi',
            ward=self.ward,
            village='Rugi Village',
            created_by=self.user,
            registration_source=Household.RegistrationSource.UPLOAD,
        )

        self.assertEqual(
            household.registration_source,
            Household.RegistrationSource.UPLOAD
        )

    def test_household_string_representation(self):
        household = Household.objects.create(
            household_number='MUK-RUG-005',
            household_head_name='Grace Wanjiku',
            ward=self.ward,
            village='Rugi Village',
            created_by=self.user,
        )

        self.assertEqual(
            str(household),
            'MUK-RUG-005 - Grace Wanjiku'
        )

    def test_household_is_active_by_default(self):
        household = Household.objects.create(
            household_number='MUK-RUG-006',
            household_head_name='David Kamau',
            ward=self.ward,
            village='Rugi Village',
            created_by=self.user,
        )

        self.assertTrue(household.is_active)
#This verifies that the form removes unnecessary spaces while preserving valid household numbers.
    def test_household_number_is_stripped(self):
        form = HouseholdRegistrationForm(data={
        'household_number': ' MUK-RUG-007 ',
        'household_head_name': 'Samuel Kamau',
        'ward': self.ward.id,
        'village': 'Rugi Village',
        'physical_address': '',
        'phone_number': '',
    })

        self.assertTrue(form.is_valid())
        self.assertEqual(
        form.cleaned_data['household_number'],
        'MUK-RUG-007'
    )

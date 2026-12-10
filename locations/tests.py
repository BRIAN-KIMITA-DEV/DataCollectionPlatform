from django.test import TestCase
from django.db import IntegrityError, transaction

from .models import County, SubCounty, Ward


class LocationModelTests(TestCase):

    def setUp(self):
        self.county = County.objects.create(
            name="Nyeri",
            code="19"
        )

        self.sub_county = SubCounty.objects.create(
            county=self.county,
            name="Mukurwe-ini",
            code="1907"
        )

        self.ward = Ward.objects.create(
            sub_county=self.sub_county,
            name="Rugi",
            code="MUK-W01"
        )

    def test_subcounty_belongs_to_county(self):
        self.assertEqual(self.sub_county.county, self.county)

    def test_ward_belongs_to_subcounty(self):
        self.assertEqual(self.ward.sub_county, self.sub_county)

    def test_subcounty_can_access_its_wards(self):
        self.assertEqual(self.sub_county.wards.count(), 1)

    def test_duplicate_ward_name_is_not_allowed(self):
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Ward.objects.create(
                    sub_county=self.sub_county,
                    name="Rugi",
                    code="MUK-W05"
                )

    def test_duplicate_ward_code_is_not_allowed(self):
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Ward.objects.create(
                    sub_county=self.sub_county,
                    name="Another Ward",
                    code="MUK-W01"
                )
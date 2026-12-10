from django.db import models

# Create your models here.
class County(models.Model):
    name = models.CharField(max_length=100, unique=True)
    code = models.CharField(max_length=10, unique=True)

    def __str__(self):
        return self.name
    class Meta:
        verbose_name_plural = "Counties"

class SubCounty(models.Model):
    county = models.ForeignKey(County, on_delete=models.PROTECT,related_name='sub_counties')
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=10)

    class Meta:
#These prevent duplicate ward names or codes within the same sub-county.
        constraints = [
            models.UniqueConstraint(
                fields=['county', 'name'],
                name='unique_subcounty_name_per_county'
            ),
            models.UniqueConstraint(
                fields=['county', 'code'],
                name='unique_subcounty_code_per_county'
            ),
        ]
        verbose_name_plural = "SubCounties"
    def __str__(self):
        return f"{self.name} - {self.county.name}"


class Ward(models.Model):
    sub_county = models.ForeignKey(SubCounty,on_delete=models.PROTECT,related_name='wards')
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=10)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['sub_county', 'name'],
                name='unique_ward_name_per_subcounty'
            ),
            models.UniqueConstraint(
                fields=['sub_county', 'code'],
                name='unique_ward_code_per_subcounty'
            ),
        ]
        verbose_name_plural = "Wards"

    def __str__(self):
        return f"{self.name} - {self.sub_county.name}"

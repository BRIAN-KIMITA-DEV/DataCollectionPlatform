from django.contrib import admin
from .models import County, SubCounty, Ward
# Register your models here.



@admin.register(County)
class CountyAdmin(admin.ModelAdmin):
    list_display = ('name', 'code')
    search_fields = ('name', 'code')


@admin.register(SubCounty)
class SubCountyAdmin(admin.ModelAdmin):
    list_display = ('name', 'code', 'county')
    list_filter = ('county',)
    search_fields = ('name', 'code', 'county__name')


@admin.register(Ward)
class WardAdmin(admin.ModelAdmin):

    list_display = ('name', 'code', 'sub_county', 'get_county')

    list_filter = ('sub_county__county', 'sub_county')

    search_fields = ('name', 'code', 'sub_county__name', 'sub_county__county__name')
#get_county() retrieves the county associated with a ward through its sub-county.
    @admin.display(description='County')
    def get_county(self, obj):
        return obj.sub_county.county

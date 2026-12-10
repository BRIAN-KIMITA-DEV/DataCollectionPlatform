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
#list_display: Specifies the columns displayed in Django admin.
    list_display = ('name', 'code', 'sub_county')

#list_filter: Adds filters to make records easier to manage.
    list_filter = ('sub_county',)
#search_fields: Allows you to search geographical records.
    search_fields = ('name', 'code', 'sub_county__name')

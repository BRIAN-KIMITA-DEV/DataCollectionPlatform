from django.contrib.auth.decorators import login_required
from django.core import paginator
from django.shortcuts import render, redirect
from .forms import HouseholdRegistrationForm
from .models import Household
from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404
from django.views.decorators.http import require_POST
from django.http import HttpResponseForbidden
from django.contrib.auth import get_user_model

User = get_user_model()
#login_required ensures users must log in.
@login_required
def register_household(request):
    if request.method == 'POST':
        form = HouseholdRegistrationForm(request.POST)
#form.is_valid() checks submitted data.
        if form.is_valid():
#commit=False creates the object without immediately saving it.
            household = form.save(commit=False)
#created_by = request.user records who registered the household.
            household.created_by = request.user
            household.save()

            return redirect('households:list')
    else:
        form = HouseholdRegistrationForm()

    return render(request, 'households/register.html',{'form': form})
#@login_required ensures only logged-in users can access the page
@login_required
def household_list(request):
#select_related() retrieves related ward, sub-county and user information efficiently.
    households = Household.objects.select_related('ward','ward__sub_county','created_by').all()
    search_query = request.GET.get('search', '')
#This uses icontains to search without worrying about uppercase or lowercase letters
    if search_query:
       households = households.filter(household_number__icontains=search_query) | households.filter(household_head_name__icontains=search_query) | households.filter(village__icontains=search_query)
#render() sends the household records to the HTML template.
    paginator = Paginator(households, 10)
#get_page() selects the requested page.
    page_number = request.GET.get('page')
#page_obj contains the households for that page and pagination details.
    page_obj = paginator.get_page(page_number)
    return render(request, 'households/list.html', {'households': households, 'page_obj': page_obj, 'search_query': search_query})


@login_required
def household_detail(request, pk):
#get_object_or_404() retrieves the household or returns a 404 page if it doesn't exist.
    household = get_object_or_404(
#pk identifies the specific household using its database ID.
#select_related() retrieves related location and user information efficiently.
        Household.objects.select_related('ward', 'ward__sub_county','ward__sub_county__county', 'created_by'),pk=pk)
#The household object is passed to the details template.
    return render(request, 'households/detail.html',{'household': household})

#@login_required requires authentication.
@login_required
#@require_POST ensures status changes cannot happen through a simple GET request.
@require_POST
def toggle_household_status(request, pk):

    if request.user.role not in [
        User.Roles.ADMIN,
        User.Roles.MANAGER
    ]:
        return HttpResponseForbidden(
            "You do not have permission to change household status."
        )

    household = get_object_or_404(Household, pk=pk)

    household.is_active = not household.is_active
    household.save(update_fields=['is_active', 'updated_at'])

    return redirect('households:detail', pk=household.pk)
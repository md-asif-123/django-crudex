from django.shortcuts import redirect, render
from urllib import request
from .models import ChaiVariety, Store
from .forms import ChaiVarietyForm

# Create your views here.
def chai_store_view(request):
    stores = ''
    if request.method == 'POST':
        form = ChaiVarietyForm(request.POST)
        if form.is_valid():
            chai_variety = form.cleaned_data['chai_variety']
            stores = Store.objects.filter(chai_varieties=chai_variety)
    else:
        form = ChaiVarietyForm()

    return render(request, 'chai/chai_stores.html',{'stores': stores, 'form': form})

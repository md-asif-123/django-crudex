from django.http import HttpResponse
from django.shortcuts import render,redirect
from service.models import Service
from enquiry.models import Enquiry
from django.core.paginator import Paginator

def homePage(request):
    serviceData = Service.objects.all()
    paginator = Paginator(serviceData, 2)  # Show 2 services per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    data = {'serviceData':page_obj}
    return render(request,"index.html",data)

def enquiryForm(request):
    if request.method == "POST":
        msg = ""
        name = request.POST.get('fname')
        email = request.POST.get('email')
        address = request.POST.get('address')
        phone = request.POST.get('phone')

        enquiry_date = Enquiry(name=name,email=email,address=address,phone=phone)
        enquiry_date.save()
        msg = "Form Submitted Successfully"
    return render(request,"index.html", {'msg':msg})
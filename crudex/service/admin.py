from django.contrib import admin
from service.models import Service
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('service_icon','service_title','service_desc','service_image')

admin.site.register(Service,ServiceAdmin)

# Register your models here.

from django.contrib import admin
from .models import Countries, Departments, City
# Register your models here.

admin.site.register(Countries)
admin.site.register(Departments)
admin.site.register(City)
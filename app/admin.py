from django.contrib import admin

# Register your models here.
from .models import Plant, Reading

admin.site.register(Plant)
admin.site.register(Reading)
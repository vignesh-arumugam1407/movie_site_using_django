from django.contrib import admin
from . models import *
# Register your models here.

class GenerAdmin(admin.ModelAdmin):
    list_display=('name','poster','description')

admin.site.register(Geners,GenerAdmin)
admin.site.register(Movie)
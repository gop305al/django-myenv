from django.contrib import admin
from .models import school
# Register your models here.
class sch_admin(admin.ModelAdmin):
    
    list_display = ['sch_reg_id','sch_name','sch_head']

admin.site.register(school,sch_admin)
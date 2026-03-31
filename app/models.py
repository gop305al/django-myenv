from django.db import models

# Create your models here.
class school(models.Model):
    sch_reg_id = models.IntegerField(unique=True)
    sch_name = models.CharField(max_length=50)
    sch_head =models.CharField()


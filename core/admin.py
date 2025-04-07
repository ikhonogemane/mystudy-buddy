from django.contrib import admin
from . models import Module, Assignment, AssessmentMark
# Register your models here.

admin.site.register(Module)
admin.site.register(Assignment)
admin.site.register(AssessmentMark)
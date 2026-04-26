from django.contrib import admin

from myapp.models import *

# Register your models here.
admin.site.register(CustomUserModel)
admin.site.register(ProfileModel)
admin.site.register(DailyCalorieConsumedModel)
admin.site.register(DailyTotalCalorieModel)

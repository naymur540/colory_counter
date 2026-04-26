
from django.contrib import admin
from django.urls import path
from myapp.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', loginForm, name='login'),
    path('signup/', signupForm, name='signup'),
    path('logout/', logoutPage, name='logout'),
    path('home/', homePage, name='home'),
    path('profile/', profilePage, name='profile'),
    path('profile/update/', updateProfile, name='update_profile'),
    path('calories/add/', addCalorieEntry, name='add_calorie_entry'),
    path('calories/delete/<int:id>/', deleteCalorieEntry, name='delete_calorie_entry'),
    path('calories/edit/<int:id>/', editCalorieEntry, name='edit_calorie_entry'),
]

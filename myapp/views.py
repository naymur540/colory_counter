from decimal import Decimal
from pyexpat.errors import messages
from urllib import request
from django.shortcuts import render ,redirect
from .models import CustomUserModel,ProfileModel, DailyCalorieConsumedModel, DailyTotalCalorieModel
from django.contrib.auth import login,logout,authenticate,update_session_auth_hash
from .forms import ProfileForm ,DailyCalorieForm
from django.db.models import Sum
from django.utils import timezone




def loginForm(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect("home")
    return render(request,'login.html')


def signupForm(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")
        if password == confirm_password:
            user = CustomUserModel.objects.create_user(username=username, email=email, password=password)
            user.save()

            ProfileModel.objects.create(user=user)
            return redirect("login")
    return render(request,'signup.html')



def logoutPage(request):
    logout(request)
    return redirect("login")



def homePage(request):
    user = request.user
    today = timezone.now().date()

    if (user, 'profile'):
        weight = user.profile.weight
        height = user.profile.height
        age = user.profile.age
        gender = user.profile.gender

        if weight and height and age:
            if gender == "male":
                BMR = 66.47 + (13.75 * weight) + (5.003 * height) - (6.755 * age)
            else:
                BMR = 655.1 + (9.563 * weight) + (1.850 * height) - (4.676 * age)
        else:
            BMR = 0
    else:
        BMR = 0

    daily_calories = DailyCalorieConsumedModel.objects.filter(user=user, date=today)
    total_consumed = daily_calories.aggregate(Sum('calories'))['calories__sum'] or 0



    total_remaining = round(BMR - float(total_consumed), 3)
    daily_total_calories_needed = Decimal(BMR)


    daily_calorie_model = DailyTotalCalorieModel.objects.filter(user=user, date=today).first()

    if daily_calorie_model:

        daily_calorie_model.daily_total_calories_needed = daily_total_calories_needed
        daily_calorie_model.daily_total_calories_earned = total_consumed
        daily_calorie_model.daily_total_calories_deficit = daily_total_calories_needed - total_consumed
        daily_calorie_model.save()
    else:

        daily_calorie_model = DailyTotalCalorieModel.objects.create(
            user=user, date=today,
            daily_total_calories_needed=daily_total_calories_needed,
            daily_total_calories_earned=total_consumed,
            daily_total_calories_deficit=daily_total_calories_needed - total_consumed
        )

    # Retrieve all daily total calorie records for the user
    daily_total = DailyTotalCalorieModel.objects.filter(user=user)

    context = {
        "daily_calories": daily_calories,
        "total_consumed": total_consumed,
        "total_remaining": total_remaining,
        "BMR": round(BMR, 2),
        "daily_total": daily_total
    }

    return render(request, "home.html", context)


def profilePage(request):
    return render(request, "profile.html", {"user": request.user})


def updateProfile(request):
    if request.method == "POST":
        form = ProfileForm(request.POST, instance=request.user.profile)
        if form.is_valid():
            form.save()
            return redirect("profile")
    else:
        form = ProfileForm(instance=request.user.profile)
    return render(request, "profileupdate.html", {"form": form})



def addCalorieEntry(request):
    if request.method == "POST":
        form = DailyCalorieForm(request.POST)
        if form.is_valid():
            daily_calorie = form.save(commit=False)
            daily_calorie.user = request.user
            daily_calorie.save()
            return redirect("home")
    else:
        form = DailyCalorieForm()
    return render(request, "add_calorie_entry.html", {"form": form})

def deleteCalorieEntry(request, id):
    entry = DailyCalorieConsumedModel.objects.get(id=id, user=request.user)
    if entry:
        entry.delete()
    return redirect("home")

def editCalorieEntry(request, id):
    entry = DailyCalorieConsumedModel.objects.get(id=id, user=request.user)
    if request.method == "POST":
        form = DailyCalorieForm(request.POST, instance=entry)
        if form.is_valid():
            form.save()
            return redirect("home")
    else:
        form = DailyCalorieForm(instance=entry)
    return render(request, "edit_calorie_entry.html", {"form": form})



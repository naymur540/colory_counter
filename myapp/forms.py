from django import forms

from myapp.models import DailyCalorieConsumedModel, ProfileModel



class ProfileForm(forms.ModelForm):
    class Meta:
        model = ProfileModel
        fields = ['name', 'age', 'gender', 'weight' ,'height']


class DailyCalorieForm(forms.ModelForm):
    class Meta:
        model = DailyCalorieConsumedModel
        fields = ['item_name', 'calories', ]
        
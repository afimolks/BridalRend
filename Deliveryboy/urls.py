from django.urls import path
from Deliveryboy import views

app_name="Deliveryboy"

urlpatterns = [
path('homepage/',views.homepage,name="homepage"),
path('myprofile/',views.myprofile,name="myprofile"),
path('editprofile/',views.editprofile,name="editprofile"),
path('changepwd/',views.changepwd,name="changepwd"),
]

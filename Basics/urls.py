from django.urls import path
from Basics import views

urlpatterns = [
    path('Add/',views.Add,name="Add"),
    path('calc/',views.Calc,name="calc")
]

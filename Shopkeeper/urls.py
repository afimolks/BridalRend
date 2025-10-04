from django.urls import path
from Guest import views
from Shopkeeper import views

app_name="Shopkeeper"

urlpatterns = [
    path('homepage/',views.homepage,name="homepage"),
    path('myprofile/',views.myprofile,name="myprofile"),
    path('editprofile/',views.editprofile,name="editprofile"),
    path('changepwd/',views.changepwd,name="changepwd"),
    path('addproduct/',views.addproduct,name="addproduct"),
    path('delproduct/<int:did>/',views.delproduct,name="delproduct"),
    path('editproduct/<int:uid>/',views.editproduct,name="editproduct"),
    path('addphoto/<int:pid>/',views.addphoto,name="addphoto"),
    path('deletegallery/<int:did>/<int:pid>/',views.deletegallery,name="deletegallery"),
    path('addstock/<int:sid>/',views.addstock,name="addstock"),
    path('deletestock/<int:did>/<int:sid>/',views.deletestock,name="deletestock"),
    path('Ajaxsubcategory/',views.Ajaxsubcategory,name="Ajaxsubcategory"),
    
]
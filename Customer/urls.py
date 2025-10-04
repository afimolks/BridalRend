from django.urls import path
from Guest import views
from Shopkeeper import views
from Customer import views

app_name="Customer"

urlpatterns = [
    path('Homepage/',views.Homepage,name="Homepage"),
    path('Myprofile/',views.Myprofile,name="Myprofile"),
    path('Editprofile/',views.Editprofile,name="Editprofile"),
    path('Changepasswd/',views.Changepasswd,name="Changepasswd"),
    path('viewproducts/',views.viewproducts,name="viewproducts"),
    path('viewmore/<int:vid>/',views.viewmore,name="viewmore"),
    path('complaint/',views.complaint,name="complaint"),
    path('deletecom/<int:did>/',views.deletecom,name="deletecom"),
    path('Ajaxproducts/',views.Ajaxproducts,name="Ajaxproducts"),

    path('viewproduct/',views.viewproduct, name='viewproduct'),  
    path('Addcart/<int:pid>',views.Addcart, name='Addcart'),   
    path('Mycart/',views.Mycart, name='Mycart'),   
    path("DelCart/<int:did>", views.DelCart,name="delcart"),
    path("CartQty/", views.CartQty,name="cartqty"),
]
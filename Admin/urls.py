from django.urls import path
from Admin import views

app_name="Admin"

urlpatterns = [
    path('admin/',views.admin,name="Admin"),
    path('deladmin/<int:did>/',views.deladmin,name="deladmin"),
    path('update_admin/<int:uid>/',views.update_admin,name="update_admin"),
    path('district/',views.district, name="district"),
    path('deldis/<int:did>/',views.deldis,name="deldis"),
    path('editdis/<int:eid>/',views.editdis,name="editdis"),
    path('place/',views.place, name="place"),
    path('del_place/<int:did>/',views.del_place,name="del_place"),
    path('upd_place/<int:uid>/',views.upd_place,name="upd_place"),
    path('category/',views.category,name="category"),
    path('del_category/<int:did>/',views.del_category,name="del_category"),
    path('upd_category/<int:uid>/',views.upd_category,name="upd_category"),
    path('subcategory/',views.subcategory,name="subcategory"),
    path('del_subcat/<int:did>/',views.del_subcat,name="del_subcat"),
    path('upd_subcat/<int:uid>/',views.upd_subcat,name="upd_subcat"),
]


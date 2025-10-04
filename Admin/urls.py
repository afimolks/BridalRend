from django.urls import path
from Admin import views

app_name="Admin"

urlpatterns = [
    path('admin/',views.admin,name="Admin"),
    path('homepage/',views.homepage,name="homepage"),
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
    path('userlist/',views.userlist,name="userlist"),
    path('shoplist/',views.shoplist,name="shoplist"),
    path('acceptshop/<int:aid>/',views.acceptshop,name="acceptshop"),
    path('rejectshop/<int:rid>/',views.rejectshop,name="rejectshop"),
    path('deliveryboylist/',views.deliveryboylist,name="deliveryboylist"),
    path('acceptdeliveryboy/<int:aid>/',views.acceptdeliveryboy,name="acceptdeliveryboy"),
    path('rejectdeliveryboy/<int:rid>/',views.rejectdeliveryboy,name="rejectdeliveryboy"),
    path('viewcomplaint/',views.viewcomplaint,name="viewcomplaint"),
    path('reply/<int:rid>/',views.reply,name="reply"),
    path('viewstock/',views.viewstock,name="viewstock"),
]


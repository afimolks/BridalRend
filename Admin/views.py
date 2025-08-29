from django.shortcuts import render,redirect
from Admin.models import *
# Create your views here.

def admin(request):
    admindata=tbl_admin.objects.all()
    if request.method=='POST':
        admin_name=request.POST.get('txt_name')
        admin_email=request.POST.get('txt_email')
        admin_password=request.POST.get('txt_password')
        tbl_admin.objects.create(admin_name=admin_name,admin_email=admin_email,admin_password=admin_password)
        return render(request,'Admin/Admin.html',{'msg':"inserted"})
    else:
        return render(request,'Admin/Admin.html',{'admindata':admindata})
    
def deladmin(request,did):
    tbl_admin.objects.get(id=did).delete()
    return redirect('Admin:Admin')  

def update_admin(request,uid):
    admindata=tbl_admin.objects.all()
    updateadmin=tbl_admin.objects.get(id=uid)
    if request.method=='POST':
        admin_name=request.POST.get('txt_name')
        admin_email=request.POST.get('txt_email')
        admin_password=request.POST.get('txt_password')
        updateadmin.admin_name=admin_name
        updateadmin.admin_email=admin_email
        updateadmin.admin_password=admin_password
        updateadmin.save()
        return render(request,'Admin/Admin.html',{'msg':"Updated Successfully"})
    else:
        return render(request,'Admin/Admin.html',{'admindata':admindata,'updateadmin':updateadmin})


def deldis(request,did):
    tbl_district.objects.get(id=did).delete()
    # return render(request,'Admin/District.html',{'msg':"Deleted"})
    return redirect('Admin:district')

def editdis(request,eid):
    districtdata=tbl_district.objects.all()
    editdata=tbl_district.objects.get(id=eid)
    if request.method=='POST':
        districtname=request.POST.get('txt_disname')
        editdata.district_name=districtname
        editdata.save()
        return render(request,'Admin/District.html',{'msg':"Updated"})
    else:
        return render(request,'Admin/District.html',{'districtdata':districtdata,'editdata':editdata})

def district(request):
    districtdata=tbl_district.objects.all()
    if request.method=='POST':
        districtname=request.POST.get('txt_disname')
        tbl_district.objects.create(district_name=districtname)
        return render(request,'Admin/District.html',{'msg':"Inserted"})
    else:
        return render(request,'Admin/District.html',{'districtdata':districtdata})

def place(request):
    placedata=tbl_place.objects.all()
    disdata=tbl_district.objects.all()
    if request.method=='POST':
        disname=tbl_district.objects.get(id=request.POST.get('selplace'))
        place=request.POST.get('txt_place')
        tbl_place.objects.create(district=disname,place_name=place)
        return render(request,'Admin/Place.html', {'msg':"Inserted Successfully"})
    else:
        return render(request,'Admin/Place.html',{'dis':disdata, 'placedata':placedata})
    
def del_place(request,did):
    tbl_place.objects.get(id=did).delete()
    return redirect('Admin:place')

def upd_place(request,uid):
    placedata=tbl_place.objects.all()
    updateplace=tbl_place.objects.get(id=uid)
    if request.method=='POST':
        disname=tbl_district.objects.get(id=request.POST.get('selplace'))
        place=request.POST.get('txt_place')
        updateplace.district=disname
        updateplace.place_name=place
        updateplace.save()
        return render(request,'Admin/Place.html',{'msg':"Updated Successfully"})
    else:
        return render(request,'Admin/Place.html',{'placedata':placedata,'updateplace':updateplace})
                                                 
def category(request):
    cat_data=tbl_category.objects.all()
    if request.method=='POST':
        cat_name=request.POST.get('txt_catname')
        tbl_category.objects.create(category_name=cat_name)
        return render(request,'Admin/Category.html',{'msg':"Inserted Successfully"})
    else:
        return render(request,'Admin/Category.html',{'cat_data':cat_data})
    
def del_category(request,did):
    tbl_category.objects.get(id=did).delete()
    return redirect('Admin:category')

def upd_category(request,uid):
    cat_data=tbl_category.objects.all()
    update=tbl_category.objects.get(id=uid)
    if request.method=='POST':
        cat_name=request.POST.get('txt_catname')
        update.category_name=cat_name
        update.save()
        return render(request,'Admin/Category.html',{'msg':"Updated Successfully"})
    else:
        return render(request,'Admin/Category.html',{'cat_data':cat_data,'update':update})


def subcategory(request):
    subcat_data=tbl_subcategory.objects.all()
    catdata=tbl_category.objects.all()
    if request.method=='POST':
        disname=tbl_category.objects.get(id=request.POST.get('selplace'))
        subcat_name=request.POST.get('txt_subcat_name')
        tbl_subcategory.objects.create(category=disname,subcategory_name=subcat_name)
        return render(request,'Admin/Subcategory.html', {'msg':"Inserted Successfully"})
    else:
        return render(request,'Admin/Subcategory.html',{'cat':catdata, 'subcat_data':subcat_data})
    
def del_subcat(request,did):
    tbl_subcategory.objects.get(id=did).delete()
    return redirect('Admin:subcategory')

def upd_subcat(request,uid):
    cats=tbl_subcategory.objects.all()
    update_subcat=tbl_subcategory.objects.get(id=uid)
    cat=tbl_category.objects.all()
    if request.method=='POST':
        disname=tbl_category.objects.get(id=request.POST.get('selplace'))
        subcat_name=request.POST.get('txt_subcat_name')
        update_subcat.category=disname
        update_subcat.subcategory_name=subcat_name
        update_subcat.save()
        return render(request,'Admin/Subcategory.html',{'msg':"Updated Successfully"})
    else:
        return render(request,'Admin/Subcategory.html',{'cat':cat,'update_subcat':update_subcat,'subcat_data':cats})






    


from django.shortcuts import render,redirect
from Admin.models import *
from Guest.models import *
from Shopkeeper.models import *

# Create your views here.
def homepage(request):
    return render(request,'Shopkeeper/HomePage.html')

def myprofile(request):
    #data=tbl_shop.objects.get(id=pid)
    shopdata=tbl_shop.objects.get(id=request.session['sid'])
    return render(request,'Shopkeeper/MyProfile.html',{'shopdata':shopdata})

def editprofile(request):
    plcdata=tbl_place.objects.all()
    disdata=tbl_district.objects.all()
    shopdata=tbl_shop.objects.get(id=request.session['sid'])
    if request.method=='POST':
        name=request.POST.get('txt_shopname')
        email=request.POST.get('txt_email')
        contact=request.POST.get('txt_contact')
        address=request.POST.get('txt_address')
        photo=request.FILES.get('txt_photo')
        proof=request.FILES.get('txt_proof')
        place=tbl_place.objects.get(id=request.POST.get('selplace'))
        shopdata.shop_name=name
        shopdata.shop_email=email
        shopdata.shop_contact=contact
        shopdata.shop_address=address
        shopdata.shop_photo=photo
        shopdata.shop_proof=proof
        shopdata.place=place

        shopdata.save()
        return render(request,'Shopkeeper/EditProfile.html',{'msg':"updated"})
    else:
        return render(request,'Shopkeeper/EditProfile.html',{'shopdata':shopdata,'disdata':disdata,'data':plcdata})

def changepwd(request):
    shopdata=tbl_shop.objects.get(id=request.session['sid'])
    dbpass=shopdata.shop_password
    if request.method=='POST':
        old=request.POST.get('txt_oldpassword')
        new=request.POST.get('txt_newpassword')
        cpass=request.POST.get('txt_confirmpwd')
        if dbpass==old:
            if new==cpass:
                shopdata.shop_password=new
                shopdata.save()
                return render(request,'Shopkeeper/Changepassword.html',{'msg':"password changed"})
            else:
                return render(request,'Shopkeeper/Changepassword.html',{'msg':"password does not match"})
        else:
            return render(request,{'msg':"invalid old password"})
    else:
        return render(request,'Shopkeeper/Changepassword.html')

def addproduct(request):
    pro=tbl_product.objects.all()
    cat=tbl_category.objects.all()
    if request.method=='POST':
        proname=request.POST.get('txt_product')
        prophoto=request.FILES.get('txt_photo')
        proprice=request.POST.get('txt_price')
        prodescription=request.POST.get('txt_description')
        subcategory=tbl_subcategory.objects.get(id=request.POST.get('sel_subcat'))
        tbl_product.objects.create(product_name=proname,product_photo=prophoto,product_price=proprice,product_description=prodescription,subcategory=subcategory,shop=tbl_shop.objects.get(id=request.session['sid']))
        return render(request,'Shopkeeper/AddProduct.html',{'msg':"Inseted Successfully"})
    else:
        return render(request,'Shopkeeper/AddProduct.html',{'pro':pro,'cat':cat})

def delproduct(request,did):
    tbl_product.objects.get(id=did).delete() 
    return redirect('Shopkeeper:addproduct')

def editproduct(request,uid):
    catdata=tbl_category.objects.all()
    #product=tbl_product.objects.all()
    edit=tbl_product.objects.get(id=uid)
    if request.method=='POST':
        proname=request.POST.get('txt_product')
        prophoto=request.FILES.get('txt_photo')
        proprice=request.POST.get('txt_price')
        prodescription=request.POST.get('txt_description')
        subcategory=tbl_subcategory.objects.get(id=request.POST.get('sel_subcat'))
        edit.product_name=proname
        edit.product_photo=prophoto
        edit.product_price=proprice
        edit.product_description=prodescription
        edit.subcategory=subcategory
        edit.shop=tbl_shop.objects.get(id=request.session['sid'])
        edit.save()
        return render(request,'Shopkeeper/AddProduct.html',{'msg':"updated Successfully"})
    else:
        return render(request,'Shopkeeper/AddProduct.html',{'edit':edit,'cat':catdata})
    
def addphoto(request,pid):
    gal=tbl_gallery.objects.filter(id=pid)
    if request.method=='POST':
        file=request.FILES.get('txt_files')
        tbl_gallery.objects.create(gallery_file=file,product=tbl_product.objects.get(id=pid))
        return render(request,'Shopkeeper/Gallery.html',{'pid':pid,'gal':gal})
    else:
        return render(request,'Shopkeeper/Gallery.html',{'gal':gal,'pid':pid})

def deletegallery(request,did,pid):
    tbl_gallery.objects.get(id=did).delete()
    return redirect('Shopkeeper:addphoto',pid)    

def addstock(request,sid):
    stockdata=tbl_stock.objects.filter(id=sid)
    if request.method=='POST':
        count=request.POST.get('txt_count')
        tbl_stock.objects.create(stock_count=count,product=tbl_product.objects.get(id=sid))
        return render(request,'Shopkeeper/Stock.html',{'stockdata':stockdata,'sid':sid})
    else:
         return render(request,'Shopkeeper/Stock.html',{'stockdata':stockdata,'sid':sid})  

def deletestock(request,did,sid):
    tbl_stock.objects.get(id=did).delete()
    return redirect('Shopkeeper:addstock',sid)      
    

def Ajaxsubcategory(request):
    subcat=tbl_subcategory.objects.filter(category=request.GET.get('disid'))
    return render(request,"Shopkeeper/Ajaxsubcategory.html",{'data':subcat})

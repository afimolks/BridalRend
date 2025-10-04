from django.shortcuts import render,redirect
from Admin.models import *
from Guest.models import*
# Create your views here.

def index(request):
    return render(request,'Guest/index.html')

def userregistration(request):
    disdata=tbl_district.objects.all()
    plcdata=tbl_place.objects.all()
    if request.method=='POST':
        user_name=request.POST.get('txt_username')
        user_email=request.POST.get('txt_email')
        user_contact=request.POST.get('txt_contact')
        user_address=request.POST.get('txt_address')
        user_gender=request.POST.get('txt_gender')
        user_photo=request.FILES.get('txt_photo')
        #user_district=request.POST.get('selname')
        user_place=tbl_place.objects.get(id=request.POST.get('selplace'))
        user_password=request.POST.get('txt_password')
        tbl_user.objects.create(user_name=user_name,user_email=user_email,user_contact=user_contact,user_address=user_address,user_gender=user_gender,user_photo=user_photo,place=user_place,user_password=user_password)
        return render(request,'Guest/UserRegistration.html',{'msg':"Inserted Successfully" })
    else:
        return render(request,'Guest/UserRegistration.html',{'disdata':disdata,'plcdata':plcdata})
    

def shopregistration(request):
    disdata=tbl_district.objects.all()
    plcdata=tbl_place.objects.all()
    if request.method=='POST':
        shop_name=request.POST.get('txt_shopname')
        shop_email=request.POST.get('txt_email')
        shop_contact=request.POST.get('txt_contact')
        shop_address=request.POST.get('txt_address')
        shop_proof=request.FILES.get('txt_proof')
        shop_photo=request.FILES.get('txt_photo')
        shop_place=tbl_place.objects.get(id=request.POST.get('selplace'))
        shop_password=request.POST.get('txt_password')
        tbl_shop.objects.create(shop_name=shop_name,shop_email=shop_email,shop_contact=shop_contact,shop_address=shop_address,shop_proof=shop_proof,shop_photo=shop_photo,place=shop_place,shop_password=shop_password)
        return render(request,'Guest/ShopRegistration.html',{'msg':"Inserted Successfully" })
    else:
        return render(request,'Guest/ShopRegistration.html',{'plcdata':plcdata,'disdata':disdata})

#def del_shop(request,uid):
#    tbl_shop.objects.get(id=uid).delete()
#    return redirect('Guest:shop_registration')

def deliveryboyregistration(request):
    disdata=tbl_district.objects.all()
    plcdata=tbl_place.objects.all()
    if request.method=='POST':
        deliveryboy_name=request.POST.get('txt_deliveryboyname')
        deliveryboy_email=request.POST.get('txt_email')
        deliveryboy_contact=request.POST.get('txt_contact')
        deliveryboy_address=request.POST.get('txt_address')
        deliveryboy_proof=request.FILES.get('txt_proof')
        deliveryboy_photo=request.FILES.get('txt_photo')
        deliveryboy_place=tbl_place.objects.get(id=request.POST.get('selplace'))
        deliveryboy_password=request.POST.get('txt_password')
        tbl_deliveryboy.objects.create(deliveryboy_name=deliveryboy_name,deliveryboy_email=deliveryboy_email,deliveryboy_contact=deliveryboy_contact,deliveryboy_address=deliveryboy_address,deliveryboy_proof=deliveryboy_proof,deliveryboy_photo=deliveryboy_photo,place=deliveryboy_place,deliveryboy_password=deliveryboy_password)
        return render(request,'Guest/DeliveryboyRegistration.html',{'msg':"Inserted Successfully" })
    else:
        return render(request,'Guest/DeliveryboyRegistration.html',{'disdata':disdata,'plcdata':plcdata})
    
def login(request):
    if request.method=='POST':
        email=request.POST.get('txt_email')
        password=request.POST.get('txt_password')

        usercount=tbl_user.objects.filter(user_email=email,user_password=password).count()
        shopcount=tbl_shop.objects.filter(shop_email=email,shop_password=password).count()
        admincount=tbl_admin.objects.filter(admin_email=email,admin_password=password).count()
        dlvryboycount=tbl_deliveryboy.objects.filter(deliveryboy_email=email,deliveryboy_password=password).count()

        if usercount>0:
            userdata=tbl_user.objects.get(user_email=email,user_password=password)
            request.session['uid']=userdata.id
            return redirect('Customer:Homepage')
        elif shopcount>0:
            shopdata=tbl_shop.objects.get(shop_email=email,shop_password=password)
            request.session['sid']=shopdata.id
            return redirect('Shopkeeper:homepage')
        elif admincount>0:
            admindata=tbl_admin.objects.get(admin_email=email,admin_password=password)
            request.session['aid']=admindata.id
            return redirect('Admin:homepage')
        elif dlvryboycount>0:
            delvrydata=tbl_deliveryboy.objects.get(deliveryboy_email=email,deliveryboy_password=password)
            request.session['did']=delvrydata.id
            return redirect('Deliveryboy:homepage')
                
        else:
            return render(request,'Guest/LoginPage.html',{'msg':"Invalid Login"})
    else:
        return render(request,'Guest/LoginPage.html')    

#ajax
def AjaxPlace(request):
    place=tbl_place.objects.filter(district=request.GET.get('disid'))
    return render(request,"Guest/Ajaxplace.html",{'data':place})


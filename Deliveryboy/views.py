from django.shortcuts import render
from Admin.models import *
from Guest.models import *
from Shopkeeper.models import *


# Create your views here.
def homepage(request):
    return render(request,'Deliveryboy/Homepage.html')

def myprofile(request):
    dlvrydata=tbl_deliveryboy.objects.get(id=request.session['did'])
    return render(request,'Deliveryboy/MyProfile.html',{'dlvrydata':dlvrydata})

def editprofile(request):
    dlvrydata=tbl_deliveryboy.objects.get(id=request.session['did'])
    plcdata=tbl_place.objects.all()
    disdata=tbl_district.objects.all()
    if request.method=='POST':
        name=request.POST.get('txt_dlvryname')
        email=request.POST.get('txt_email')
        contact=request.POST.get('txt_contact')
        address=request.POST.get('txt_address')
        photo=request.FILES.get('txt_photo')
        proof=request.FILES.get('txt_proof')
        place=tbl_place.objects.get(id=request.POST.get('selplace'))
        dlvrydata.deliveryboy_name=name
        dlvrydata.deliveryboy_email=email
        dlvrydata.deliveryboy_contact=contact
        dlvrydata.deliveryboy_address=address
        dlvrydata.deliveryboy_photo=photo
        dlvrydata.deliveryboy_proof=proof
        dlvrydata.place=place
        dlvrydata.save()
        return render(request,'Deliveryboy/EditProfile.html',{'msg':"updated"})
    return render(request,'Deliveryboy/EditProfile.html',{'dlvrydata':dlvrydata,'plcdata':plcdata,'disdata':disdata})

def changepwd(request):
    dlvrydata=tbl_deliveryboy.objects.get(id=request.session['did'])
    dbpass=dlvrydata.deliveryboy_password
    if request.method=='POST':
        old=request.POST.get('txt_oldpassword')
        new=request.POST.get('txt_newpassword')
        cpass=request.POST.get('txt_confirmpwd')
        if dbpass==old:
            if new==cpass:
                dlvrydata.deliveryboy_password=new
                dlvrydata.save()
                return render(request,'Deliveryboy/ChangePassword.html',{'msg':"password changed"})
            else:
                return render(request,'Deliveryboy/ChangePassword.html',{'msg':"password does not match"})
        else:
            return render(request,{'msg':"invalid old password"})
    else:
        return render(request,'Deliveryboy/ChangePassword.html')



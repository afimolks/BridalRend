from django.shortcuts import render,redirect
from Admin.models import *
from Guest.models import*
from Shopkeeper.models import*
from Customer.models import*
from django.db.models import Sum
from django.http import JsonResponse
# Create your views here.

def Homepage(request):
    return render(request,'Customer/HomePage.html')

def Myprofile(request):
    i=tbl_user.objects.get(id=request.session['uid'])
    return render(request,'Customer/MyProfile.html',{'i':i})

def Editprofile(request):
    disdata=tbl_district.objects.all()
    plcdata=tbl_place.objects.all()
    i=tbl_user.objects.get(id=request.session['uid'])
    if request.method=='POST':
        name=request.POST.get('txt_username')
        email=request.POST.get('txt_email')
        contact=request.POST.get('txt_contact')
        address=request.POST.get('txt_address')
        gender=request.POST.get('txt_gender')
        photo=request.FILES.get('txt_photo')
        #user_district=request.POST.get('selname')
        place=tbl_place.objects.get(id=request.POST.get('selplace'))
        i.user_name=name
        i.user_email=email
        i.user_contact=contact
        i.user_address=address
        i.user_photo=photo
        i.place=place

        i.save()
        return render(request,'Customer/EditProfile.html',{'msg':"updated"})
    else:
        return render(request,'Customer/EditProfile.html',{'i':i,'disdata':disdata,'data':plcdata})

def Changepasswd(request):
    usrdata=tbl_user.objects.get(id=request.session['uid'])
    dbpass=usrdata.user_password
    if request.method=='POST':
        old=request.POST.get('txt_oldpassword')
        new=request.POST.get('txt_newpassword')
        cpass=request.POST.get('txt_confirmpwd')
        if dbpass==old:
            if new==cpass:
                usrdata.user_password=new
                usrdata.save()
                return render(request,'Customer/ChangePwd.html',{'msg':"password changed"})
            else:
                return render(request,'Customer/ChangePwd.html',{'msg':"password does not match"})
        else:
            return render(request,{'msg':"invalid old password"})
    else:
        return render(request,'Customer/ChangePwd.html')
    
def viewproducts(request):
    pro=tbl_product.objects.all()
    cat=tbl_category.objects.all()
    return render(request,'Customer/ViewProducts.html',{'pro':pro,'cat':cat})    

def viewmore(request,vid):
    i=tbl_product.objects.get(id=vid)
  
    a=tbl_gallery.objects.filter(product=vid)
    return render(request,'Customer/ViewMore.html',{'product':i,'a':a})

def complaint(request):
    com=tbl_complaint.objects.all()
    if request.method=='POST':
        title=request.POST.get('txt_title')
        content=request.POST.get('txt_content')
        user=tbl_user.objects.get(id=request.session['uid'])
        tbl_complaint.objects.create(complaint_title=title,complaint_content=content,user=user)
        return render(request,'Customer/Complaint.html',{'com':com})
    else:
        return render(request,'Customer/Complaint.html',{'com':com})
    
def deletecom(request,did):
    tbl_complaint.objects.get(id=did).delete()
    return redirect('Customer:complaint')    

def Ajaxproducts(request):
    subcat=tbl_product.objects.filter(subcategory=request.GET.get('disid'))
    return render(request,"Customer/Ajaxproducts.html",{'data':subcat})

def viewproduct(request):
    if "uid" in request.session:
        ar=[1,2,3,4,5]
        parry=[]
        avg=0
        product = tbl_product.objects.all()
        for i in product:
            total_stock = tbl_stock.objects.filter(product=i.id).aggregate(total=Sum('stock_count'))['total']
            total_cart = tbl_cart.objects.filter(product=i.id, cart_status=1).aggregate(total=Sum('cart_qty'))['total']
            # print(total_stock)
            # print(total_cart)
            if total_stock is None:
                total_stock = 0
            if total_cart is None:
                total_cart = 0
            total =  total_stock - total_cart
            i.total_stock = total

            tot=0
            ratecount=tbl_rating.objects.filter(product=i.id).count()
            if ratecount>0:
                ratedata=tbl_rating.objects.filter(product=i.id)
                for j in ratedata:
                    tot=tot+j.rating_data
                    avg=tot//ratecount
                    #print(avg)
                parry.append(avg)
            else:
                parry.append(0)
            # print(parry)
        datas=zip(product,parry)
        return render(request,"Customer/ViewProduct.html",{"product":datas,"ar":ar})
    else:
        return redirect("Guest:LoginForm")

def Addcart(request,pid):
    productdata=tbl_product.objects.get(id=pid)
    Userdata=tbl_user.objects.get(id=request.session["uid"])
    bookingcount=tbl_booking.objects.filter(user=Userdata,booking_status=0).count()
    if bookingcount>0:
        bookingdata=tbl_booking.objects.get(user=Userdata,booking_status=0)
        cartcount=tbl_cart.objects.filter(booking=bookingdata,product=productdata).count()
        if cartcount>0:
            msg="Already added"
            return render(request,"Customer/ViewProduct.html",{'msg':msg})
        else:
            tbl_cart.objects.create(booking=bookingdata,product=productdata)
            msg="Added To cart"
            return render(request,"Customer/ViewProduct.html",{'msg':msg})
    else:
        bookingdata = tbl_booking.objects.create(user=Userdata)
        tbl_cart.objects.create(booking=tbl_booking.objects.get(id=bookingdata.id),product=productdata)
        msg="Added To cart"
        return render(request,"Customer/ViewProduct.html",{'msg':msg})

def Mycart(request):
    if "uid" in request.session:
        if request.method=="POST":
            bookingdata=tbl_booking.objects.get(id=request.session["bookingid"])
            bookingdata.booking_amount=request.POST.get("carttotalamt")
            bookingdata.booking_status=1
            bookingdata.save()
            cart = tbl_cart.objects.filter(booking=bookingdata)
            for i in cart:
                i.cart_status = 1
                i.save()
            return redirect("Customer:productpayment")
        else:
            bookcount = tbl_booking.objects.filter(user=request.session["uid"],booking_status=0).count()
            if bookcount > 0:
                book = tbl_booking.objects.get(user=request.session["uid"],booking_status=0)
                request.session["bookingid"] = book.id
                cart = tbl_cart.objects.filter(booking=book)
                for i in cart:
                    total_stock = tbl_stock.objects.filter(product=i.product.id).aggregate(total=Sum('stock_count'))['total']
                    total_cart = tbl_cart.objects.filter(product=i.product.id, cart_status=1).aggregate(total=Sum('cart_qty'))['total']
                    # print(total_stock)
                    # print(total_cart)
                    if total_stock is None:
                        total_stock = 0
                    if total_cart is None:
                        total_cart = 0
                    total =  total_stock - total_cart
                    i.total_stock = total
                return render(request,"Customer/MyCart.html",{'cartdata':cart})
            else:
                return render(request,"Customer/MyCart.html")
    else:
        return redirect("Guest:LoginForm")
        

def DelCart(request,did):
   tbl_cart.objects.get(id=did).delete()
   return redirect("Customer:Mycart")

def CartQty(request):
   qty=request.GET.get('QTY')
   cartid=request.GET.get('ALT')
   cartdata=tbl_cart.objects.get(id=cartid)
   cartdata.cart_qty=qty
   cartdata.save()
   return redirect("Customer:Mycart")   


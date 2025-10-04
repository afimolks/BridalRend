from django.db import models
from Admin.models import*

# Create your models 

class tbl_user(models.Model):
    user_name=models.CharField(max_length=30)
    user_email=models.CharField(max_length=30)
    user_contact=models.CharField(max_length=30)
    user_address=models.CharField(max_length=30)
    user_gender=models.CharField(max_length=30)
    user_photo=models.FileField(upload_to="Assets/User/Photo/")
    user_password=models.CharField(max_length=30)
    place=models.ForeignKey(tbl_place,on_delete=models.CASCADE)

class tbl_shop(models.Model):
    shop_name=models.CharField(max_length=30)
    shop_email=models.CharField(max_length=30)
    shop_contact=models.CharField(max_length=30)
    shop_address=models.CharField(max_length=30)
    shop_photo=models.FileField(upload_to="Assets/Shop/Photo/")
    shop_proof=models.FileField(upload_to="Assets/Shop/Proof/")
    shop_password=models.CharField(max_length=30)
    shop_status=models.IntegerField(default=0)
    place=models.ForeignKey(tbl_place,on_delete=models.CASCADE)   

class tbl_deliveryboy(models.Model):
    deliveryboy_name=models.CharField(max_length=30)
    deliveryboy_email=models.CharField(max_length=30)
    deliveryboy_contact=models.CharField(max_length=30)
    deliveryboy_address=models.CharField(max_length=30)
    deliveryboy_photo=models.FileField(upload_to="Assets/Deliveryboy/Photo/")
    deliveryboy_proof=models.FileField(upload_to="Assets/Deliveryboy/Proof/")
    deliveryboy_password=models.CharField(max_length=30)
    deliveryboy_status=models.IntegerField(default=0)
    place=models.ForeignKey(tbl_place,on_delete=models.CASCADE)

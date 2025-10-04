from django.db import models
from Admin.models import *
from Guest.models import *

# Create your models here.
class tbl_product(models.Model):
    product_name=models.CharField(max_length=30)
    product_photo=models.FileField(upload_to="Assets/Shop/Photo/")
    product_price=models.CharField(max_length=20)
    product_description=models.CharField(max_length=100)
    subcategory=models.ForeignKey(tbl_subcategory,on_delete=models.CASCADE)
    shop=models.ForeignKey(tbl_shop,on_delete=models.CASCADE)

class tbl_gallery(models.Model):
    gallery_file=models.FileField(upload_to="Assets/Shop/File")
    product=models.ForeignKey(tbl_product,on_delete=models.CASCADE)

class tbl_stock(models.Model):
    stock_count=models.IntegerField()
    stock_date=models.DateField(auto_now_add=True)
    product=models.ForeignKey(tbl_product,on_delete=models.CASCADE)



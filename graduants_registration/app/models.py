from django.db import models

class gradregistrationModel(models.Model):
    infoID = models.AutoField(primary_key = True)
    lastname = models.CharField(max_length=60)
    firstname = models.CharField(max_length=60)
    email = models.EmailField()
    phone = models.CharField(max_length=60)
    department = models.CharField(max_length=100)
    matricNum = models.CharField(max_length=30)
    parentLastname = models.CharField(max_length=60)
    parentFirstname = models.CharField(max_length=60)
    parentEmail = models.EmailField()
    parentPhone= models.CharField(max_length=60)
    passport= models.CharField(max_length=60)


    class Meta:
        db_table="registrationInfo_tbl"

# class Image(models.Model):
#     caption = models.CharField(max_length=50) 
#     # image_name = models.CharField(max_length=100)
#     image = models.ImageField(upload_to="img/%y")
#     # dateAdded=models.DateTimeField(auto_now_add=True)


#     class Meta:
#         db_table="passport_tbl"



# Create your models here.

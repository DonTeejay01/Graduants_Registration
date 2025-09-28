from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import gradregistrationModel
from django.core.files.storage import default_storage
import random




def registrationform(request):
    try:
        if request.method == "POST":
            form = request.POST
            saveData = gradregistrationModel.objects.create(
            firstname = form['firstname'],
            lastname = form['lastname'],
            email = form['email'],
            phone = form['phone'],
            department = form['department'],
            matricNum = form['matricNum'],
            parentLastname = form['parentLastname'],
            parentFirstname = form['parentFirstname'],
            parentEmail = form['parentEmail'],
            parentPhone = form['parentPhone']
            )
            message = "Thanks for contacting us"
            return render(request, "home.html", {"message": message })
            
        else:
            message = "INVALID request"
            return render(request, "home.html", {"message": message })
    except Exception as error:
        message = "something went wrong, please try again. Error: ".str(error)
        return render(request, "home.html", {"message": message })


def updateform(request):
    try:
        id = 0
        if request.method == "POST":
            form = request.POST
            id = form['id']
            record = gradregistrationModel.objects.get(infoID=id)
            record.firstname = form['firstname']
            record.lastname = form['lastname']
            record.email = form['email']
            record.phone = form['phone']
            record.department = form['department']
            record.matricNum = form['matricNum']
            record.parentLastname = form['parentLastname']
            record.parentFirstname = form['parentFirstname']
            record.parentEmail = form['parentEmail']
            record.parentPhone = form['parentPhone']
            record.save()
            message = "profile updated successfully"
            return redirect('/update/?id=' + str(id) + '&message=' + message)

            
        else:
            message = "INVALID request"
            return redirect('/records/?message=' + message)
    except Exception as error:
        message = "something went wrong, please try again. Error: ".str(error)
        return redirect('/records/?message=' + message)

def passportupload(request):
    try:
        if request.method == "POST":
            uploadedfile = request.FILES["passport"]
            form = request.POST
            id = form['id']
            # print(uploadedfile)
            location= "passports/"
            getextension = uploadedfile.name.split('.')
            randomname = str(random.randint(1, 999999999999))
            filename = randomname+"."+getextension[1]
            default_storage.save(location+filename, uploadedfile)
            getlocation = default_storage.url(location+filename)
            record = gradregistrationModel.objects.get(infoID=id)
            record.passport = getlocation
            record.save()
            message = "success "
            return redirect('/passport_upload/?id=' + str(id) + '&message=' + message)

    except Exception as error:
        message = "something went wrong, please try again. Error: ".str(error)
        return redirect('/passport_upload/?id=' + str(id) + '&message=' + message)

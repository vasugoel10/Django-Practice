from django.shortcuts import render
from django.http import HttpResponse
from app1 import models
# Create your views here.
UserDetails=[]
Data=[]
Dat=[]
def index(request):
    return HttpResponse("<h1> Hello World</h1>" \
    "<h2> Hello world </h2>" \
    "<h6> hello world </h6>")

def templateRenderFunc(request):
    return render (request,'index.html')
def Formrender(request):
    return render(request,'form.html')

def DataCollector(request):
    if request.method=='POST':
        name=request.POST.get("name")
        UserDetails.append(name)
    context={"data":UserDetails}
    return render(request,
                  'form1.html',context)
def DataC(request):
    if request.method=='POST':
        obj=models.User()
        name=request.POST.get("name")
        phone=request.POST.get("phone")
        obj.name=name
        obj.phone=phone
        Data.append(obj)
    content="<table border='1px'><tr><td>Name</td><td>PhoneNumber</td></tr>"
    for i in Data:
        content+="<tr><td>"+i.name+"</td><td>"+i.phone+"</td></tr>"

    content+="</table>"
    return HttpResponse(content)
def Data(request):
    if request.method=='POST':
        object=models.Username()
        first_name=request.POST.get("First name")
        Last_name=request.POST.get("Last name")
        phone=request.POST.get("phone")
        email=request.POST.get("E-mail")
        object.first_name=first_name
        object.last_name=Last_name
        object.phone=phone
        object.email=email
        Dat.append(object)
    content="<table border='1px'><tr><td>First Name</td><td>Last Name</td><td>Full name</td><td>Phone</td><td>E-mail</td></tr>"
    for i in Dat:
        content+="<tr><td>"+i.first_name.capitalize()+"</td><td>"+i.last_name.capitalize()+"</td><td>"+i.first_name.capitalize()+" "+i.last_name.capitalize()+"</td><td>"+i.phone+"</td><td>"+i.email+"</td></tr>"

    content+="</table>"
    return HttpResponse(content)

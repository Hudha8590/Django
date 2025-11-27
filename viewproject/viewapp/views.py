
from django.http import HttpResponse
from django.shortcuts import render,redirect
from django.http import JsonResponse
from django.views import View

# Create your views here.
def home(request):
    return HttpResponse('<h1>Welcome Home!</h1>')

def about(request):
    return HttpResponse("this is the about page")

def dashboard(request):
    data={
        "name":"Hudha",
        "age":22
    }
    return render(request,'dashboard.html',data)

def user_data(request):
    return JsonResponse({'name':'Hudha','role':'Developer'})

def go_to_home(request):
    return redirect('home')

class AboutView(View):
    def get(self,request):
        return HttpResponse("this a a class based view")
    
class ContactView(View):
    def get(self,request):
        datas={
            "code":12345,
            "Alph":"ABCD"
        }
        return render(request,'new.html',datas)


from django.shortcuts import render
# Create your views here.

from django.http import HttpResponse
# http://127.0.0.1:8000/users/message
def greet(request):
    return HttpResponse("hi,gm")
def get_name(request):
    return HttpResponse("hi,gn")
def details(request):
    return HttpResponse([{
"name": "amit",
"email":"amit@gmail.com",
"address":"hyd"
},
{
"name": "hanu",
"email":"hanu@gmail.com",
"address":"hyd",
}])
"""
to create an api which takes the name as input and returns it with  as greet message
"""
def greet_to_user(request,name,age):
    return HttpResponse(f"hii {name} good morning\n"
                        f"you are {age} years old")





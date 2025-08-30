from django.http import HttpResponse
from django.views.generic.base import View
from django.shortcuts import render
 
# Create your views here.
class HelloWorld(View):
    def get(self, request):
        data = {
            'name':'Ivan Cueva',
            'age': 24,
            'codes': ['python','django','react','javascript']
        }
        return render(request,'hello_world.html',context=data)
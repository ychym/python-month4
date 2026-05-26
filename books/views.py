from django.shortcuts import render
from django.http import HttpResponse
from datetime import datetime

def home_view(request):
    if request.method == 'GET':
        return HttpResponse('Hello World')
    
def fav_book_view(request):
    if request.method == 'GET':
        context = {
            'title':'My favorite book',
            'name':'Markumdar unu',
            'author':'K.Satkanov',
            'characters':[
                'Gapyr',
                'Aaly',
                'Alykul',
                'Joomart'
            ]
        }
    return render(request, 'fav_book.html', context)
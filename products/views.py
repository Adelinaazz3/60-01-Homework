from django.shortcuts import render
from django.http import HttpResponse



def product_list(request):
   if request.method == 'GET':
    return HttpResponse(' Кимчи,Раппоки,рамен,Пульгоки,Ттокбокки')
   
def date_and_time(request):
     if request.method == 'GET':
        return HttpResponse('Текущее дата и время в Asia/Bishkek,%d-%m-%y %H;%M:%S')

def my_biography (request):
   if request.method == 'GET':
      return HttpResponse('<img src = "file:///home/adelina/Downloads/b324b3266ac211ee8f7e6a0259d7362a.jpeg" <p> Меня зовут Адэлина и я решила для себя что стану улучашть свои навыки в программировании !!')       



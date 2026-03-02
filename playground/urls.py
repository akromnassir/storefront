from django.urls import path 
from . import views 

# URLConf Model: 
urlpatterns = [
    path("hello/", views.say_hello), 
    
]
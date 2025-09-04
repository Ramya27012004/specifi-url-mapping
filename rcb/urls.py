from django.urls import path
from rcb.views import *
app_name='somthingsmothing'
urlpatterns=[
    path('captain/',captain,name='captain'),
]
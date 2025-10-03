from django.urls import path

from . import views

urlpatterns = [
    path("reviews/antivirusreviews", views.antivirusreviews, name="antivirus"), 
    path("reviews/computerreviews", views.computerreviews, name="computerreviews"),



    path("home" , views.home, name="Home"),
    path("tech_shop_page", views.tech_shop_page, name= "tech_shop_page"),
    path("news", views.news, name= "news"),


]
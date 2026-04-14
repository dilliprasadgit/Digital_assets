from django.urls import path
from .views import add_securecredentials,edit_securecredentials,delete_securecredentials,view_securecredentials

urlpatterns =[
    path("add/",add_securecredentials),
    path("view/",view_securecredentials),
    path("<int:id>/edit/", edit_securecredentials),
    path("<int:id>/delete/", delete_securecredentials),
]
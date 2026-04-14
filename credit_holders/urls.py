from django.urls import path 
from .views import add_creditholders,edit_creditholders,delete_creditholders,view_creditholders

urlpatterns=[
    path("add/", add_creditholders),
    path("view/", view_creditholders),
    path("<int:id>/edit/", edit_creditholders),
    path("<int:id>/delete/", delete_creditholders)
]
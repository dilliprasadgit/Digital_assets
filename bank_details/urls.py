from django.urls import path
from .views import add_bankdetails,view_bankdetails,edit_bankdetails,delete_bankdetails


urlpatterns = [
    path("add/", add_bankdetails),
    path("view/", view_bankdetails),
    path("<int:id>/edit/", edit_bankdetails),
    path("<int:id>/delete/", delete_bankdetails)
]
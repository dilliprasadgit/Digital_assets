from django.urls import path
from .views import add_documents,view_documents,edit_document,delete_document


urlpatterns=[
    path("add/",add_documents),
    path("view/",view_documents),
    path("<int:id>/edit/",edit_document),
    path("<int:id>/delete/",delete_document),
]
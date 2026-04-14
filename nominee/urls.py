from django.urls import path
from .views import add_nominee,submit_claim,claim_status

urlpatterns =[
    path('nominee/add/',add_nominee),
    path('submit/claim/',submit_claim),
    path('claim/view/',claim_status)

]
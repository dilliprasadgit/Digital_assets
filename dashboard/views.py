from django.shortcuts import render,redirect
from django.contrib.auth.decorators import login_required
from bank_details.models import BankDetails
from nominee.models import Nominee
from secure_credentials.models import SecureCredential
from documents.models import Document
from credit_holders.models import CreditHolders

# Create your views here.


# @login_required
# def dashboard_view(request):
#         bank_count =BankDetails.objects.filter(user=request.user).count()
#         document_count = Document.objects.filter(user=request.user).count()
#         secure_count=SecureCredential.objects.filter(user=request.user).count()
#         credit_count = CreditHolders.objects.filter(user=request.user).count()

#         context={
#                 "bank_count":bank_count,
#                 "document_count":document_count,
#                 "secure_count":secure_count,
#                 "credit_count":credit_count
#         }
#         if not request.user.is_authenticated:
#             return redirect("/login")

#         return render(request, "dashboard.html",context)



@login_required
def dashboard_view(request):

    # ✅ Your own data counts
    bank_count = BankDetails.objects.filter(user=request.user).count()
    document_count = Document.objects.filter(user=request.user).count()
    secure_count = SecureCredential.objects.filter(user=request.user).count()
    credit_count = CreditHolders.objects.filter(user=request.user).count()

    # ✅ Check approved nominee access
    approved_nominees = Nominee.objects.filter(
        son=request.user,
        is_approved=True
    )

    # 👉 Father data counts
    father_bank_count = 0
    father_document_count = 0
    father_secure_count = 0
    father_credit_count = 0

    for n in approved_nominees:
        father = n.father

        father_bank_count += BankDetails.objects.filter(user=father).count()
        father_document_count += Document.objects.filter(user=father).count()
        father_secure_count += SecureCredential.objects.filter(user=father).count()
        father_credit_count += CreditHolders.objects.filter(user=father).count()

    context = {
        # Your data
        "bank_count": bank_count,
        "document_count": document_count,
        "secure_count": secure_count,
        "credit_count": credit_count,

        # Father data (after approval)
        "father_bank_count": father_bank_count,
        "father_document_count": father_document_count,
        "father_secure_count": father_secure_count,
        "father_credit_count": father_credit_count,
    }

    return render(request, "dashboard.html", context)
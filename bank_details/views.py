from django.shortcuts import render,redirect
from django.contrib.auth.decorators import login_required
from .models import BankDetails

# Create your views here.

@login_required
def add_bankdetails(request):
    if request.method == "POST":
        bank_name = request.POST.get("bank_name", "")
        branch_details = request.POST.get("branch", "")
        account_number = request.POST.get("account_number", "")
        ifsc_code = request.POST.get("ifsc", "")
        type_of_account = request.POST.get("account_type", "")
        contact_details_of_officials = request.POST.get("phone", "")
        bankdetails = BankDetails.objects.create(
            user=request.user,
            bank_name=bank_name,
            branch_details=branch_details,
            account_number=account_number,
            ifsc_code=ifsc_code,
            type_of_account=type_of_account,
            contact_details_of_officials=contact_details_of_officials
        )
        bankdetails.save()
        return redirect("/bankdetails/view/")
    return render(request, "add_bankdetails.html")


from nominee.models import Nominee

@login_required
def view_bankdetails(request):
    if request.method == "GET":
        bankdetails = BankDetails.objects.filter(user=request.user)
        
        approved_nominees = Nominee.objects.filter(son=request.user, is_approved=True)
        father_users = [n.father for n in approved_nominees]
        if father_users:
            bankdetails = bankdetails | BankDetails.objects.filter(user__in=father_users)
            
        return render(request, "view_bankdetails.html", {"bankdetails": bankdetails})

@login_required
def edit_bankdetails(request, id):
    if request.method == "POST":
        bank_name = request.POST.get("bank_name", "")
        branch_details = request.POST.get("branch", "")
        account_number = request.POST.get("account_number", "")
        ifsc_code = request.POST.get("ifsc", "")
        type_of_account = request.POST.get("account_type", "")
        contact_details_of_officials = request.POST.get("phone", "")
        bankdetails = BankDetails.objects.get(id=id)
        bankdetails.bank_name = bank_name
        bankdetails.branch_details = branch_details
        bankdetails.account_number = account_number
        bankdetails.ifsc_code = ifsc_code
        bankdetails.type_of_account = type_of_account
        bankdetails.contact_details_of_officials = contact_details_of_officials
        bankdetails.save()
        return redirect("/bankdetails/view/")
    bankdetails = BankDetails.objects.get(id=id)
    return render(request, "edit_bankdetails.html", {"bankdetails": bankdetails})


@login_required
def delete_bankdetails(request, id):
    bankdetails = BankDetails.objects.get(id=id)
    bankdetails.delete()
    return redirect("/bankdetails/view/")
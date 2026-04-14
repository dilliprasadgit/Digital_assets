from django.shortcuts import render,redirect
from django.contrib.auth.decorators import login_required
from .models import CreditHolders

# Create your views here.



@login_required
def add_creditholders(request):
    if request.method == "POST":
        holder_name = request.POST.get("holder_name", "")
        phone = request.POST.get("phone", "")
        amount = request.POST.get("amount", "")
        interest = request.POST.get("interest", "")
        address = request.POST.get("address", "")
        creditholders = CreditHolders.objects.create(
            user=request.user,
            holder_name=holder_name,
            phone=phone,
            amount=amount,
            interest=interest,
            address=address
        )
        creditholders.save()
        return redirect("/creditholders/view/")
    return render(request, "add_creditholders.html")

from nominee.models import Nominee

@login_required
def view_creditholders(request):
    if request.method == "GET":
        creditholders = CreditHolders.objects.filter(user=request.user)
        
        approved_nominees = Nominee.objects.filter(son=request.user, is_approved=True)
        father_users = [n.father for n in approved_nominees]
        if father_users:
            creditholders = creditholders | CreditHolders.objects.filter(user__in=father_users)
            
        return render(request, "view_creditholders.html", {"creditholders": creditholders})

@login_required
def edit_creditholders(request, id):
    if request.method == "POST":
        holder_name = request.POST.get("holder_name", "")
        phone = request.POST.get("phone", "")
        amount = request.POST.get("amount", "")
        interest = request.POST.get("interest", "")
        address = request.POST.get("address", "")
        creditholders = CreditHolders.objects.get(id=id)
        creditholders.holder_name = holder_name
        creditholders.phone = phone
        creditholders.amount = amount
        creditholders.interest = interest
        creditholders.address = address
        creditholders.save()
        return redirect("/creditholders/view/")
    creditholders = CreditHolders.objects.get(id=id)
    return render(request, "edit_creditholders.html", {"creditholders": creditholders})

@login_required
def delete_creditholders(request, id):
    creditholders = CreditHolders.objects.get(id=id)
    creditholders.delete()
    return redirect("/creditholders/view/")
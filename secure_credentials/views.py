from django.shortcuts import render,redirect
from django.contrib.auth.decorators import login_required
from .models import SecureCredential


# Create your views here.



@login_required
def add_securecredentials(request):
    if request.method == 'POST':
        account_type = request.POST.get("account_type","")
        username = request.POST.get("username","")
        secret = request.POST.get("secret","")
        securecredentials = SecureCredential.objects.create(
            user = request.user,
            account_type=account_type,
            username=username,
            secret=secret
      )
        securecredentials.save()
        return redirect('/securecredentials/view/')
    return render(request,"add_securecredentials.html")


from nominee.models import Nominee

@login_required
def view_securecredentials(request):
    if request.method == "GET":
        securecredentials = SecureCredential.objects.filter(user=request.user)
        
        approved_nominees = Nominee.objects.filter(son=request.user, is_approved=True)
        father_users = [n.father for n in approved_nominees]
        if father_users:
            securecredentials = securecredentials | SecureCredential.objects.filter(user__in=father_users)
            
        return render(request, "view_securecredentials.html",{"securecredentials":securecredentials})


@login_required
def edit_securecredentials(request,id):
    if request.method == "POST":
        account_type = request.POST.get("account_type","")
        username = request.POST.get("username","")
        secret = request.POST.get("secret","")
        securecredentials = SecureCredential.objects.get(id=id)
        securecredentials.account_type = account_type
        securecredentials.username = username
        securecredentials.secret = secret
        securecredentials.save()
        return redirect("/securecredentials/view/")
    securecredentials = SecureCredential.objects.get(id=id)
    return render(request,"edit_securecredentials.html",{"securecredentials":securecredentials})


@login_required
def delete_securecredentials(request,id):
    securecredentials = SecureCredential.objects.get(id=id)
    securecredentials.delete()
    return redirect("/securecredentials/view/")
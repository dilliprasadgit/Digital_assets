from django.shortcuts import render,redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.shortcuts import render, redirect
import supabase
from .models import Nominee
from supabase import create_client
from decouple import config




SUPABASE_URL=config('SUPABASE_URL')
SUPABASE_KEY =config('SUPABASE_KEY')

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

# Create your views here.




@login_required
def add_nominee(request):
    if request.method == "POST":
        son_username = request.POST.get("son_username")
        relationship = request.POST.get("relationship")

        print("SON USERNAME:", son_username)  # debug

        # Safe query (no crash)
        son = User.objects.filter(username=son_username).first()

        if not son:
            return render(request, "add_nominee.html", {
                "error": "User not found"
            })

        if son == request.user:
            return render(request, "add_nominee.html", {
                "error": "You cannot add yourself"
            })

        Nominee.objects.create(
            father=request.user,
            son=son,
            relationship=relationship
        )

        return redirect("/dashboard")

    return render(request, "add_nominee.html")



@login_required
def submit_claim(request):
    if request.method == "POST":
        uploaded_file = request.FILES.get("certificate")

        # Find nominee record where THIS user is son
        nominee = Nominee.objects.filter(
            son=request.user
        ).first()

        if not nominee:
            return render(request, "submit_claim.html", {
                "error": "No nominee record found"
            })

        # Upload to Supabase
        file_path = f"certificates/{request.user.id}_{uploaded_file.name}"

        supabase.storage.from_("documents").upload(
            file_path,
            uploaded_file.read()
        )

        file_url = supabase.storage.from_("documents").get_public_url(file_path)

        
        nominee.death_certificate = file_url
        nominee.is_claimed = True
        nominee.save()

        return redirect("/dashboard")

    return render(request, "submit_claim.html")


@login_required
def claim_status(request):
    
    # Get all nominee records where user is SON
    claims = Nominee.objects.filter(son=request.user)

    return render(request, "view_claim.html", {
        "claims": claims
    })
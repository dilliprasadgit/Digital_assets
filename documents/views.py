
import uuid
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from supabase import create_client
from .models import Document
from decouple import config
from nominee.models import Nominee



SUPABASE_URL=config('SUPABASE_URL')
SUPABASE_KEY =config('SUPABASE_KEY')


supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

BUCKET_NAME = "documents"



@login_required
def add_documents(request):
    if request.method == 'POST':
        name = request.POST.get("name", "")
        description = request.POST.get("description", "")
        uploaded_file = request.FILES.get("document_file")

        file_url = None

        if uploaded_file:
            # Unique file name (avoid duplicate error)
            file_path = f"{request.user.id}/{uuid.uuid4()}_{uploaded_file.name}"

            # Upload file
            supabase.storage.from_(BUCKET_NAME).upload(
                file_path,
                uploaded_file.read(),
                {"content-type": uploaded_file.content_type}
            )

            # Get public URL
            file_url = supabase.storage.from_(BUCKET_NAME).get_public_url(file_path)

        # Save in DB
        Document.objects.create(
            user=request.user,
            name=name,
            description=description,
            file=file_url
        )

        return redirect('/document/view/')

    return render(request, "add_documents.html")





@login_required
def view_documents(request):
    documents = Document.objects.filter(user=request.user)
    
    approved_nominees = Nominee.objects.filter(son=request.user, is_approved=True)
    father_users = [n.father for n in approved_nominees]
    if father_users:
        documents = documents | Document.objects.filter(user__in=father_users)
        
    documents = documents.order_by('-created_at')
    return render(request, "views_documents.html", {"documents": documents})



@login_required
def edit_document(request, id):
    document = get_object_or_404(Document, id=id, user=request.user)

    if request.method == 'POST':
        document.name = request.POST.get("name", "")
        document.description = request.POST.get("description", "")
        uploaded_file = request.FILES.get("document_file")

        if uploaded_file:
            # Optional: delete old file (if exists)
            try:
                if document.file:
                    old_path = document.file.split("/")[-2] + "/" + document.file.split("/")[-1]
                    supabase.storage.from_(BUCKET_NAME).remove([old_path])
            except:
                pass  # ignore if fails

            # Upload new file
            file_path = f"{request.user.id}/{uuid.uuid4()}_{uploaded_file.name}"

            supabase.storage.from_(BUCKET_NAME).upload(
                file_path,
                uploaded_file.read(),
                {"content-type": uploaded_file.content_type}
            )

            document.file = supabase.storage.from_(BUCKET_NAME).get_public_url(file_path)

        document.save()
        return redirect("/document/view/")

    return render(request, "edit_document.html", {"document": document})



@login_required
def delete_document(request, id):
    document = get_object_or_404(Document, id=id, user=request.user)

    # Delete file from Supabase
    try:
        if document.file:
            file_parts = document.file.split("/")
            file_path = f"{file_parts[-2]}/{file_parts[-1]}"
            supabase.storage.from_(BUCKET_NAME).remove([file_path])
    except:
        pass  # avoid crash

    document.delete()
    return redirect("/document/view/")
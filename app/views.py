from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib import messages
from .models import Note

def indexView(req):
    notes = Note.objects.all()
    return render(req, "index.html", context={
        'notes': notes
    })

def aboutView(req):
    return render(req, "about.html")

def saveDateView(req):
    if req.method == "POST":
        title = req.POST.get("title")
        description = req.POST.get("description")

        if not title or not description:
            messages.error(req, "Please fill all the fields.")
            return redirect("/")   # return early

        # if we reach here, both title and description exist
        note = Note(title=title, description=description)
        note.save()

        messages.success(req, "Details saved")
        return redirect("/")       # success redirect

    return HttpResponse("Invalid request method.")

# delete view with unique primary key
def deleteView(req, id):

    note = Note.objects.get(id=id)
    note.delete()
    messages.success(req, "Note deleted successfully.")
    return redirect("/") 

def updateViewPage(req, id):
    note = Note.objects.get(id=id)
    if req.method == 'POST':
        title = req.POST.get("title", "")
        description = req.POST.get("description", "")
        published = req.POST.get("published", True)
        published = 1 if published == 'on' else 0
        if not title or not description:
            messages.error(req, "Please fill all the fields.")
        
        note.title = title
        note.description = description
        note.isPublished = bool(published)
        note.save()

        messages.success(req, "Note updated successfully.")

    return render(req, "component/editPage.html", context={
        'note': note
    }) 
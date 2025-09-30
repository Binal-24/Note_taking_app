from .views import indexView, aboutView, saveDateView, deleteView, updateViewPage
from django.urls import path

urlpatterns = [
    path("", indexView, name="index"),
    path("about", aboutView, name="about"),
    path("save-note", saveDateView, name="save_note"),
    path("delete-note/<int:id>", deleteView, name="delete_note"),
    path("update-note/<int:id>", updateViewPage, name="update_note")
]
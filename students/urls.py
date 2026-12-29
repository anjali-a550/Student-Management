from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("student/add/", views.student_add, name="student_add"),
    path("student/<int:student_id>/edit/", views.student_edit, name="student_edit"),
    path("student/<int:student_id>/delete/", views.student_delete, name="student_delete"),
    path("csv/export/", views.export_csv, name="export_csv"),
    path("csv/update/", views.update_csv_record, name="update_csv_record"),
    path("api/students/", views.api_students, name="api_students"),
    path("api/students/<int:student_id>/", views.api_student_detail, name="api_student_detail"),
]

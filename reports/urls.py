from django.urls import path
from .views import *

urlpatterns = [
    path("student/", student_report, name="student_report"),
    path("teacher/", teacher_report, name="teacher_report"),
    path("admin/", admin_report, name="admin_report"),
    path("export/", export_csv, name="export_csv"),
]

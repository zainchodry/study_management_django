from django.urls import path
from .views import *

urlpatterns = [
    path("teacher/", teacher_assignments, name="teacher_assignments"),
    path("create/", create_assignment, name="create_assignment"),
    path("student/", student_assignments, name="student_assignments"),
    path("submit/<int:pk>/", submit_assignment, name="submit_assignment"),
    path("review/<int:pk>/", review_submissions, name="review_submissions"),
    path("status/<int:sid>/<str:status>/", update_status, name="update_status"),
]

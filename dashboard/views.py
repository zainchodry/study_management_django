from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from accounts.models import User
from assignments.models import Assignment, Submission

@login_required
def dashboard_view(request):
    user = request.user

    if user.role == "ADMIN":
        context = {
            "total_users": User.objects.count(),
            "teachers": User.objects.filter(role="TEACHER").count(),
            "students": User.objects.filter(role="STUDENT").count(),
            "assignments": Assignment.objects.count(),
            "submissions": Submission.objects.count(),
            "pending": Submission.objects.filter(status="PENDING").count(),
        }

    elif user.role == "TEACHER":
        my_assignments = Assignment.objects.filter(teacher=user)
        context = {
            "my_assignments": my_assignments.count(),
            "submissions": Submission.objects.filter(assignment__in=my_assignments).count(),
            "pending": Submission.objects.filter(assignment__in=my_assignments, status="PENDING").count(),
            "approved": Submission.objects.filter(assignment__in=my_assignments, status="APPROVED").count(),
        }

    else:  # STUDENT
        context = {
            "total": Submission.objects.filter(student=user).count(),
            "pending": Submission.objects.filter(student=user, status="PENDING").count(),
            "approved": Submission.objects.filter(student=user, status="APPROVED").count(),
            "rejected": Submission.objects.filter(student=user, status="REJECTED").count(),
        }

    return render(request, "dashboard.html", context)

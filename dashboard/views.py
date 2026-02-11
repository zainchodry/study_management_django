from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from accounts.models import User
from assignments.models import Assignment, Submission

@login_required
def admin_dashboard(request):
    """Admin dashboard view - only accessible to admins"""
    if request.user.role != "ADMIN":
        return render(request, "403.html", status=403)
    
    context = {
        "total_users": User.objects.count(),
        "teachers": User.objects.filter(role="TEACHER").count(),
        "students": User.objects.filter(role="STUDENT").count(),
        "assignments": Assignment.objects.count(),
        "submissions": Submission.objects.count(),
        "pending": Submission.objects.filter(status="PENDING").count(),
    }
    return render(request, "admin_dashboard.html", context)


@login_required
def teacher_dashboard(request):
    """Teacher dashboard view - only accessible to teachers"""
    if request.user.role != "TEACHER":
        return render(request, "403.html", status=403)
    
    my_assignments = Assignment.objects.filter(teacher=request.user)
    context = {
        "my_assignments": my_assignments.count(),
        "submissions": Submission.objects.filter(assignment__in=my_assignments).count(),
        "pending": Submission.objects.filter(assignment__in=my_assignments, status="PENDING").count(),
        "approved": Submission.objects.filter(assignment__in=my_assignments, status="APPROVED").count(),
    }
    return render(request, "teacher_dashboard.html", context)


@login_required
def student_dashboard(request):
    """Student dashboard view - only accessible to students"""
    if request.user.role != "STUDENT":
        return render(request, "403.html", status=403)
    
    context = {
        "total": Submission.objects.filter(student=request.user).count(),
        "pending": Submission.objects.filter(student=request.user, status="PENDING").count(),
        "approved": Submission.objects.filter(student=request.user, status="APPROVED").count(),
        "rejected": Submission.objects.filter(student=request.user, status="REJECTED").count(),
    }
    return render(request, "student_dashboard.html", context)


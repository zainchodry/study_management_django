from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from accounts.models import User
from assignments.models import Assignment, Submission
from django.http import HttpResponse
import csv

@login_required
def student_report(request):
    subs = Submission.objects.filter(student=request.user)
    return render(request, "student.html", {"subs": subs})


@login_required
def teacher_report(request):
    my_assignments = Assignment.objects.filter(teacher=request.user)
    subs = Submission.objects.filter(assignment__in=my_assignments)
    return render(request, "teacher.html", {"subs": subs})


@login_required
def admin_report(request):
    return render(request, "admin.html", {
        "users": User.objects.count(),
        "assignments": Assignment.objects.count(),
        "submissions": Submission.objects.count(),
    })


@login_required
def export_csv(request):
    response = HttpResponse(content_type="text/csv")
    response["Content-Disposition"] = 'attachment; filename="submissions.csv"'

    writer = csv.writer(response)
    writer.writerow(["Student", "Assignment", "Status"])

    for s in Submission.objects.all():
        writer.writerow([s.student.email, s.assignment.title, s.status])

    return response

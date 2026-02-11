from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from accounts.models import User
from assignments.models import Assignment, Submission
import csv
from django.http import HttpResponse

@login_required
def student_report(request):
    subs = Submission.objects.filter(student=request.user)
    return render(request, "reports/student.html", {"subs": subs})

@login_required
def teacher_report(request):
    assignments = Assignment.objects.filter(teacher=request.user)
    subs = Submission.objects.filter(assignment__in=assignments)
    return render(request, "reports/teacher.html", {"subs": subs})

@login_required
def admin_report(request):
    users = User.objects.count()
    assignments = Assignment.objects.count()
    submissions = Submission.objects.count()
    return render(request, "reports/admin.html", {"users": users, "assignments": assignments, "submissions": submissions})

@login_required
def export_csv(request):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="submissions.csv"'

    writer = csv.writer(response)
    writer.writerow(['Student', 'Assignment', 'Submitted At', 'Status'])

    submissions = Submission.objects.all()
    for sub in submissions:
        writer.writerow([sub.student.email, sub.assignment.title, sub.submitted_at, sub.status])

    return response

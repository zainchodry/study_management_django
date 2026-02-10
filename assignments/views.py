from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Assignment, Submission
from .forms import AssignmentForm, SubmissionForm
from django.core.mail import send_mail
from django.conf import settings

@login_required
def teacher_assignments(request):
    assignments = Assignment.objects.filter(teacher=request.user)
    return render(request, "teacher_list.html", {"assignments": assignments})

@login_required
def create_assignment(request):
    if request.user.role != "TEACHER":
        return redirect("login")
    form = AssignmentForm(request.POST or None)
    if form.is_valid():
        obj = form.save(commit=False)
        obj.teacher = request.user
        obj.save()
        return redirect("teacher_assignments")
    return render(request, "create.html", {"form": form})

@login_required
def student_assignments(request):
    assignments = Assignment.objects.all()
    return render(request, "student_list.html", {"assignments": assignments})

@login_required
def submit_assignment(request, pk):
    assignment = get_object_or_404(Assignment, pk=pk)
    form = SubmissionForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        obj = form.save(commit=False)
        obj.assignment = assignment
        obj.student = request.user
        obj.save()
        return redirect("student_assignments")
    return render(request, "submit.html", {"form": form})

@login_required
def review_submissions(request, pk):
    assignment = get_object_or_404(Assignment, pk=pk)
    submissions = Submission.objects.filter(assignment=assignment)
    return render(request, "review.html", {"submissions": submissions})

def update_status(request, sid, status):
    sub = get_object_or_404(Submission, id=sid)
    sub.status = status
    sub.save()

    send_mail(
        subject=f"Assignment {status}",
        message=f"Your submission for '{sub.assignment.title}' was {status}.",
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[sub.student.email],
    )

    return redirect("review_submissions", sub.assignment.id)
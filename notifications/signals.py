from django.core.mail import send_mail
from django.conf import settings
from django.db.models.signals import post_save
from django.dispatch import receiver
from assignments.models import Assignment, Submission
from .models import Notification
from accounts.models import User

@receiver(post_save, sender=Assignment)
def notify_students(sender, instance, created, **kwargs):
    if created:
        students = User.objects.filter(role="STUDENT")
        for s in students:
            Notification.objects.create(
                user=s,
                message=f"New assignment: {instance.title}"
            )
            send_mail(
                subject="New Assignment",
                message=f"A new assignment '{instance.title}' has been posted.",
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[s.email],
            )

@receiver(post_save, sender=Submission)
def notify_teacher(sender, instance, created, **kwargs):
    if created:
        teacher = instance.assignment.teacher
        Notification.objects.create(
            user=teacher,
            message=f"{instance.student.email} submitted {instance.assignment.title}"
        )
        send_mail(
            subject="New Submission",
            message=f"{instance.student.email} submitted '{instance.assignment.title}'.",
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[teacher.email],
        )

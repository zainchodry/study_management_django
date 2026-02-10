from django.shortcuts import render, redirect
from . models import *
from . forms import *
from django.contrib import messages
from django.contrib.auth import logout as auth_logout
from django.urls import reverse_lazy
from django.contrib.auth.views import LoginView
from . forms import *

class CustomLoginView(LoginView):
    authentication_form = LoginForm
    template_name = 'login.html'
    redirect_authenticated_user = True

    def get_success_url(self):
        user = self.request.user

        if user.role == 'ADMIN':
            return reverse_lazy('admin_dashboard')

        elif user.role == 'TEACHER':
            return reverse_lazy('teacher_dashboard')

        else:
            return reverse_lazy('student_dashboard')

def register(request):
    form = RegisterForm()
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Acccount Were created Successfully")
            return redirect('login')
    context = {
        'form':form
    }
    return render(request, 'register.html', context)


def profile_view(request):
    profile = request.user.profile
    form = ProfileForm(request.POST or None, instance=profile)
    if form.is_valid():
        form.save()
        return redirect("profile")
    return render(request, "profile.html", {"form": form})

def logout(request):
    auth_logout(request)
    messages.success(request, "You Logout Successfully")
    return redirect('login')

from django.urls import path
from . views import *

urlpatterns = [
    path("register/", register, name="register"),
    path("login/", CustomLoginView.as_view(), name="login"),
    path("logout/", logout, name="logout"),
    path("profile/", profile_view, name="profile"),
]
